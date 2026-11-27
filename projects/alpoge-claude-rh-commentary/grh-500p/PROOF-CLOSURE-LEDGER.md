# 终端证明义务台账（闭合阶段 01，v0.108）

## v0.330 Witt 整除、Period 自由基与局部 Kummer 配对（2026-11-27）

固定上游源提交 72fead102f663d5c7a407964a13dc0cf9d977207。实际读取证明体及 blob：

| 文件（grh-compact/src 下） | Blob SHA | 本轮核查 |
|---|---|---|
| Lib/PadicHodge/PeriodRings/ThetaKernel.lean | ab5766dd9ea95412ad15247cef74b9b701250797 | Witt 常数坐标整除、mu_dvd、tau_dvd、OFlat shiftDiff |
| Lib/PadicHodge/WachKisin/PeriodMatrixBasis.lean | cd91a46eb5624b88af20a96d0450bdf059994b93 | exists_basis、自由基、精确整除输出 |
| Lib/PadicHodge/WachKisin/HodgeFrame.lean | 158f4df424f222f593b6f2baee57a294ab221f03 | chart S 完备性、adicBasis、恒等坐标 |
| Lib/PadicHodge/PeriodRings/AmaxStructure.lean | 1be9736d2c48bece6dd038c72d14b6f807cff9df | free_finite_of_rank_le 的局部环前件 |
| Lib/PadicHodge/Comparison/CrystallineLimit.lean | e3cf139874cd85a9e5642c277e8b51b9343add9a | radius_lemma 逐次近似、幂级数评价及矩阵消去 |
| Lib/General/Algebra/SuccessiveApprox.lean | 1bcb1c8715abfd85113cc5a689fa53efeb9398ac | mem_range_of_approx 的差分满射/单射条件 |
| Lib/ClassField/GaloisCohomology/CyclicNorm.lean | eb86cbd498391565d44bce3d4a2d1744035de521 | cokerKerIndex_local_units |
| Lib/ClassField/LocalDuality/RealPlaceSymbols.lean | d97e1769676c0f51145e5266fb2234dffdd7d81c | classOfInv、cyclicClass、Kummer cocycle 计数及非退化接口 |

本轮补写：先由 Witt 零次坐标整除与 p 饱和性证明全 Frobenius 核中的 mu 整除，再由 Frobenius 双射推出 tau 整除，明确避免循环；展开 Period matrix 对应模的分离、p 无挠、z 模 p 单射与秩界，说明有限自由基及 Q、Z 的输出，并保留 p 不整除 delta 的精确整除前件；展开 Radius lemma 的 z 进分离、差分逐次近似、阶乘估值校正、常数项单位及 p^(2δ) 两次近似形成 p^(4δ) 的矩阵分解；核对局部乘 n 的 cokerKerIndex、Hilbert 90 exact sequence、classOfInv/cyclicClass 与 Kummer cup 的非退化链。

主稿从 6455 行/242380 字符增至 6694 行/248875 字符，净增 239 行/6495 字符。136 个旧标签保留，148 处静态引用可解析，环境嵌套检查通过；主稿回读与写入内容一致。主稿提交 f987d9d7e42bf877f73cd3fae0a69ce39c79b8f7，blob e1cd67820f9e45d428571623f39cb010a066fb23。

未完成项：Witt 坐标整除底层证明的独立数学复核；Period adicBasis/有限自由基的 Lean 内核重放；Radius 逐层近似的完整传递依赖与收敛独立证明；Kummer、局部 Brauer 不变量及范数判据的原始文献版本/假设逐条比对。固定源提交的 combined status 无状态项，PR 触发 workflow runs 为空；本地容器有 XeLaTeX/latexmk，但无仓库工作树，且无 Lean/Lake 可执行文件，因此本轮未运行 Lean 或整稿编译。不能据此宣称 GRH 已独立证明。

## v0.329 Period 矩阵与有限模逐级化简（2026-11-27）

固定源 72fead102f663d5c7a407964a13dc0cf9d977207。实际核对：

| 文件（grh-compact/src 下） | Blob SHA | 对应 |
|---|---|---|
| Lib/PadicHodge/WachKisin/CrystallinePeriodMatrix.lean | cf83fda104fb44177d374d62f06b4d6e68e3db08 | exists_isPeriodMatrix，第34行起 |
| Lib/PadicHodge/PeriodRings/ThetaKernel.lean | ab5766dd9ea95412ad15247cef74b9b701250797 | mu_dvd、tau_dvd，第200行附近 |
| Lib/PadicHodge/PeriodRings/FundamentalKernel.lean | 7d78ffa669acc35996f315cfe18ac1dc43649fb9 | pow_smul_mem_range_BPlus 与核识别 |
| Lib/PadicHodge/Comparison/CrystallineLimit.lean | e3cf139874cd85a9e5642c277e8b51b9343add9a | radius_lemma，第60行起，末尾矩阵消去 |
| Lib/Adelic/Cartan/ProjectiveModules.lean | 284b9007cf1c69d6bfd81a4896aa55ca42684ea6 | devissage_induction，第59行起 |

补写一般有限模短正合列与 Cartier 对偶的核像计数、两组诱导正交条件和有限群归纳；该归纳只依赖平凡模底例，不要求 Z^1 右正合。核对 Fontaine 核的公共 μ 幂下降、Period 矩阵的全层过滤整化及过渡矩阵固定性，展开 τ 除性对 μ 除性的归约；补写 Radius lemma 末尾两次 p^(2δ) 整矩阵近似形成 p^(4δ) 张成的代数分解。主链 6455 行，242380 字符，136 个标签，148 个静态引用，环境嵌套检查通过。

仍待独立验收：Witt 常数坐标除性、BPlus 除性与 contraction、Period 矩阵整除测试、自由基与 radius 逐层近似及收敛、Kummer 底例的局部不变量与文献、完整 Lean 依赖及当前 XeLaTeX 编译。不宣称 GRH 已独立证明。

主链提交 6bc60374828d67d045c7462693d027f82deae95a，blob d12bcca695f8a8fbde0fbf1913db95d064cf5a0c。

## v0.328 Fontaine 基本列与 Frame 格子（2026-11-27）

固定源 72fead102f663d5c7a407964a13dc0cf9d977207。实际回读的相关证明体及定位：

| 文件（grh-compact/src 下） | Blob SHA | 对应 |
|---|---|---|
| Lib/PadicHodge/PeriodRings/BdR.lean | 326d41233ac7638a50194f3ade22350c9b038ad5 | fundamental_sequence_surjective，第209行起 |
| Lib/PadicHodge/WachKisin/FrameTheorem.lean | 57d6daa6060f9f00eb27be6525460ba942a73f08 | frame_theorem，第52行起 |
| Lib/PadicHodge/WachKisin/PeriodMatrixFrame.lean | 348d083320f3e9f59100db1a2f96f5a3f8e92923 | exists_frame，第53行起 |
| Lib/PadicHodge/PeriodRings/AmaxStructure.lean | 1be9736d2c48bece6dd038c72d14b6f807cff9df | free_finite_of_rank_le，第97行起 |
| Lib/ClassField/LocalDuality/RealPlaceSymbols.lean | d97e1769676c0f51145e5266fb2234dffdd7d81c | char_eq_zero_of_cyclicClass_eq_zero，第173行起 |

另读取 PeriodMatrixBasis 的相关段落，搜索定位 CrystallinePeriodMatrix.exists_isPeriodMatrix 与 ThetaKernel.tau_dvd_of_theta_frobEnd。复查对称跳跃窗口 [-h,h] 的矩阵高度为 2h，而格子夹逼损失为 h；已纠正本轮初稿混淆的高度。给出两侧夹逼的矩阵推导，明确逐层除性才供格子相等，并保留 radius_lemma 的尺度前件。区分 Fontaine period 环满射与 Bloch–Kato 上同调正合列，不以取不变元保持右正合作假设。补足平凡有限模 Kummer 计数及循环类非退化的条件式归约；在有理秩有限的前提下，用有限评价联合单射到有限自由整模证明晶体 cocycle 有限生成。

仍待验收：period 矩阵构造、逐层除性、radius_lemma、Fontaine 近似与环比较、有限有理秩的深层前件、循环类局部不变量和一般有限模逐级化简。未独立比对文献、运行 Lean 或 XeLaTeX，不宣称 GRH 已独立证明。

主链提交 377dd2871d43089d03508f85688b46b1d2928f63、b27d35c957bed7b42ebda56bc0bdc5a76a749010，最终 blob 0093aff7d667ca04b98fd207d5776fb62960a25c。

## v0.327 Hodge 展开与晶体余限制（2026-11-27）

固定源 72fead102f663d5c7a407964a13dc0cf9d977207。实际核对证明体：

| 文件（grh-compact/src 下） | Blob SHA | 对应 |
|---|---|---|
| New/Lift/HodgeExpansion.lean | 7f8955989647bee0ddf549506d1488cf09536046 | Hodge 基泛函展开、配对饱和及指数 |
| New/Lift/CokernelKillers.lean | ba8a479cecd29393b86e3f320991c20baf108487 | Tate 格子乘 tau 幂返回整格 |
| Lib/PadicHodge/Limit/HodgeTateProjectors.lean | 85c85f24bb9967c3756ca427557244bb92638686 | holdsCorestrictions |
| Lib/ClassField/LocalDuality/RealPlaceSymbols.lean | d97e1769676c0f51145e5266fb2234dffdd7d81c | card_mul_card_le_of_orthogonal、局部对偶整除 |
| Lib/PadicHodge/BlochKato/BlochKato.lean | 473db3c6fdc1933e64363113b083af69340b648b | finrank_eq、exists_coboundary_eq_smul |

补写 Hodge 基展开及乘法子幺半群饱和证明、晶体余限制的左陪集有限求和和 period coboundary 见证、最大正交子群返回及有限群基数整除，给出晶体 cocycle 秩的传统条件式计算及清分母。源 Bloch–Kato、Bellaïche 的引用位置已读取，未独立查阅原文；不可将源证明改写成未经核验的文献黑箱。实际 frame theorem、Fontaine 基本正合列、Hodge 类型泛函、逐级化简的 Kummer 非退化性、局部不变量与投影公式及完整晶体秩有限生成仍待验收。未运行 Lean 独立重放或 XeLaTeX 编译，不宣称 GRH 已独立证明。

主链提交 d4fa52d5bcafc2a69f9880a4ca11d284aa2b994b，blob 505d70ccdc63527aa3d3c7652451f06190a52ba4。

## v0.326 安全性差分与局部对偶指数（2026-11-27）

固定源 72fead102f663d5c7a407964a13dc0cf9d977207；本轮实际核对如下源证明体：

| 文件（grh-compact/src 下） | Blob SHA | 对应 |
|---|---|---|
| New/Lift/LongGap.lean | a94786663aac435dfc1ec846046c87f00ddad141 | HasDeepPoint、四组安全性与最近切点传播 |
| New/Lift/CupProductBound.lean | a5dfa3dc1372433af295f751c4bd4917ed3e323c | of_isSafe 的连续上链比较 |
| New/Lift/HodgeExpansion.lean | 7f8955989647bee0ddf549506d1488cf09536046 | wittPairing_mem_withExponents |
| Lib/ClassField/LocalDuality/CrystallineDuality.lean | 85cabaf4fb3b68704ccdc040c34a6b4339ca9cc1 | index_mul_index_dual、relIndex_dvd_of_orthogonal |
| Lib/ClassField/LocalDuality/RealPlaceSymbols.lean | d97e1769676c0f51145e5266fb2234dffdd7d81c | local_duality_card_dvd |

另搜索定位 holdsCorestrictions 与 exists_coboundary_eq_smul，尚未完整独立核查证明体。主链新增实际条件式差分展开：先以第二、三、四组安全性提取唯一常数，再以第一组安全性比较群上链差分，near-one 给局部常值，素于 p 的指数给原群返回。局部对偶部分明确 Cartier 对偶约化、相反 Tate 扭曲保持模表示与配对而非保持原晶体像，通过最大正交乘积和余限制得到有限群整除，再作非零基数消去。

未验收首项 period 格子整性、逐字母安全性见证、晶体秩公式、正交最大性及余限制供给；完整 Lean 依赖、内核独立重放、当前 XeLaTeX 编译仍未完成。主链固定提交 973814bcafbf42ca99a7ec3e324f9dd52cfa36b2，blob 5a6dc3a1b9a30d05fe31f05509db6822d7d30c09。以上为直接接口与条件式数学推导，不宣称 GRH 已独立证明。

## v0.325 验证证据分级（2026-11-27）

固定源仍为 72fead102f663d5c7a407964a13dc0cf9d977207。以下为实际读取的文件，不是自行运行验证的输出。

| 固定文件 | Blob SHA | 核对结果 |
|---|---|---|
| grh-compact/README.md | 85d43d83a7fa3b496968ce9216f4a7d75e44e84a | 作者报告内核、Comparator v4.35.0 验证通过；未独立重放 |
| grh-compact/lean-toolchain | a6aff065db2882c535684f8c5bcd4f16e9a23915 | Lean v4.35.0 |
| grh-compact/lakefile.toml | 171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611 | 默认 Lib、New、Main；Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679 |
| grh-compact/scripts/PrintAxioms.lean | ec5adcfd7baeff36130db9a763720ba1a6567c57 | import Main；逐一打印五个终端公理 |
| grh-compact/comparator.json | 41af22dfbc5566ecd62268b4fed5548c30a8f529 | Challenge/Main、五个目标、三公理白名单、enable_nanoda=true |
| grh-compact/Challenge.lean | 4230ff8fe8b0265a44db348c22cd5f03a7c3f3fe | 五个题目占位 sorry；非默认构建目标，不等同 Main 证明含 sorry |
| grh-compact/REFERENCES.md | bc5207de20acf124d1f70c078a5157be639089b1 | 196条中57条直接核对位置，30条二手核对，7条未比对且无位置，102条无位置；另76文件未纳入核查 |

复现命令（仅记录，未执行）：在 grh-compact 运行 lake exe cache get、lake build、lake env lean scripts/PrintAxioms.lean。还需完整证明项依赖及独立核验 Comparator 输出，不用 import 搜索替代。

当前中文仓库 v0.324 记录提交 504e8ddc5bdff4b80e9b14ec582f781366ad1e96：combined status 返回空数组，PR 触发的 workflow runs 查询也为空；不能据此声称所有 Actions 均不存在或编译通过。仓库 README 列有 build.sh 与结构检查脚本；本轮没有可确认的现成远程编译运行结果，未新增 workflow 或本地交付文件。

本轮补写 smallPart 的分离、Artin–Schreier–Witt 差分、near-one 有限坐标证明，及 tame 初始公共幂的尺度前件；依赖源 KisinModuleDefs（344ef024f5ddaee84ab62c0753b8beafbfd602cb）、BdR（326d41233ac7638a50194f3ade22350c9b038ad5）、CokernelKillers（ba8a479cecd29393b86e3f320991c20baf108487）。仍未验收 period 首项格子、四对安全性、完整 cochain 比较及几何供给；不声明 GRH 已由中文稿独立证明。

## v0.324 精简版终端反向审计（2026-11-27）

当前中文主链固定源为 [72fead102f663d5c7a407964a13dc0cf9d977207](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src)。下方旧版 allChi 台账仅为历史对照，不能当作当前版的传递依赖。以下只记录实际读取的声明与直接证明体调用，不是 elaborated proof-term 全图。

| 节点 | 当前直接调用 | 状态 |
|---|---|---|
| RH、RH 别名 | New.zeta_zeros_on_line New.grh；第二个声明引用第一个 | P/S |
| Dirichlet 右半平面 | New.grh | S/O |
| Dirichlet 临界带及本原特例 | New.zeros_on_line New.grh；本原声明仅限制量词 | P/S |
| New.grh | changeLevel、entireL_ne_zero_of_primeError_le、eventually_primeError_le_rpow | S/O |
| eventually_primeError_le_rpow | exists_data、IsPolar.exists_window_sub_mul_le、star_inequality、remainder_eq、尺度界 | P/S/O |
| star_inequality | exists_family_covolumeSq_le、integral_forms_long、abs_mainHeight_add_remainder_le、尺度界 | P/S/O |
| exists_family_covolumeSq_le | short_forms、enough_forms、取像张成空间的一组基、Gram 余体积上界 | P/S/O |
| short_forms (A) | 同一正有理数缩放、seesaw、span_short_ramifiedColumns、heightPerRow_le、局部指数整性 | S/O |
| enough_forms (B) | 非零维数、exists_few_translates、ramifiedColumns_fill_rows | S/O |
| integral_forms_long (C) | exists_isFitFamily、volume_iota_eq_prod_liftVolume、heightLe_volume_rows、heightLe_volume_ratio_sq、乘积公式 | P/S/O |
| C 的局部缺陷供给 | tame_types_exponent、killsCokernel_of_isKilledBy、scaledCupBounds_of_points_at_cuts、of_isSafe | S/O |

固定源回读证据（路径相对于 grh-compact/src）：

| 文件 | Blob SHA | 实际核对位置 |
|---|---|---|
| Statements.lean | 1cd1bce93344065936b2b392b23306254e0785ef | 四种命题类型 |
| Main.lean | a5d8389131c985a0b54ce5b0e778ee5c8126a997 | 第4–13行 |
| New/Main.lean | 198ed5bf26aa294898931e0649bc2b88f1389f65 | 第121行起至末尾 |
| New/Endgame/OneSidedCriterion.lean | 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3 | 第28、73行声明定位 |
| New/Endgame/LongForms.lean | 9eff36cf003ac398fbd24361e80e95a03d0b0e05 | 第63、78行起 |
| New/Endgame/ShortAndEnough.lean | b99eea0689be372d84362c58272b705e104b6a3a | 第138、173行起 |
| New/Data/DataExist.lean | 634c6a1f88791a3bb770326785b70411e8289b41 | 第49行起的存在性前件 |
| Lib/PadicHodge/Crystalline/PairingDefs.lean | f977b856d5aa41125d21f6629a5f144d2da094d4 | exists_isKilledBy_tateDual_tensor |
| New/Lift/CupProductBound.lean | a5dfa3dc1372433af295f751c4bd4917ed3e323c | IsSafe、ScaledCupBounds、of_isSafe |

剩余验收：实际 period 格子与 smallPart 整性、晶体局部对偶、几何 theta 供给和文献精确对应；取得当前版完整证明项依赖及公理报告并独立重放；以当前主链 blob 重新编译 XeLaTeX。历史编译成功不适用于当前版本；未证明旧第211章反例的传递隔离。不计算数学证明闭合率，不宣称 GRH 已经由本稿证明。

## 历史旧版台账（原始内容保留）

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


## 统一合稿阶段01（v0.116）

固定基线 8e3d3d888d8501aafbcd5bcbc3b83a7c1f4d7c5c。停止新增平行主稿与独立证明章节。主入口 main.tex 的207个唯一 input 按文件名覆盖第19—708章，编号无遗漏；尚未逐文件核查 chapter 命令。正文源总字节1687805。原有342个文件中有107份 Markdown。将除本台账外的106份历史 Markdown 原文合订为 AUDIT-HISTORY.md，逐份核对基线文件名、blob SHA、UTF-8 字节数，总原文字节575712；合订档 blob 246d58ca3f50f0840733d070b8003e215fa7aba4（608344字节）。新 README 仅作当前导航。移除105个散落的旧 Markdown 路径（原文在合订档及固定历史提交中可查），不删除章节及证明。旧相对链接以固定基线原件为准。

### 已发现的真实重复与回填位置

| 待回填来源 | 原有章节 | 处理原则 |
|---|---|---|
| v0.115 stage_window.tex | 34、138、558、559 | 558 原文已含相同常数及显式阈值；其导数恒等式和积分细节需回填，不再新写一章 |
| v0.114 thin_pair_zh.tex | 126、560、549—556 | 126 已有薄尾积分及非主 Abel；保留主特征统一识别、有限导子 NoExc 及精确参数的增量；不要重复旧证明 |
| v0.113 uniform_bounds.tex | 583、586 | 补充统一常数4和权函数常数3，核对原定义域及符号 |
| closure-landau.tex | 562—563、565—580 | 按假设、参数、极点符号逐式比对后纳入原章 |
| closure-arithmetic.tex、closure-balance.tex | 581—588 | 章节已有核心主题；只纳入真实缺口 |
| closure-main.tex、closure-joins.tex | 564、573—580 等 | 终端 H 归约置入主稿的总论/相应章；非必要旁支仅附录 |

以上仅为回填定位，不代表数学等价或已完成内容合并。第1—18章旧稿检索无确切原件；相邻 compact/RH_Proof_74p_full.tex 的正文以 Page/section 组织，未发现 chapter 命令，不能伪造编号。第211章反例继续保留，待证明项隔离。

### 本轮构建修正

原 scripts/check_tex_structure.py 硬编码68个输入和逐文件单章，必然无法适用207个混合单章/多章文件。改为按实际文件名区间及真实 chapter 命令校验，拒绝重复路径、缺章、重复标签、未定义引用；可生成单一候选 TeX 到 build，不自动覆盖或提交。候选文本必须通过全量 XeLaTeX、数学差异、中文字体和交叉引用核查后才替换历史章文件。本地运行环境无法解析 GitHub DNS，未拉取整部工程完成实际编译。本轮仅结构盘点与文档合订，不声称全文验收。

### 原有章节清单

# 统一章节清单（固定基线）

基线：8e3d3d888d8501aafbcd5bcbc3b83a7c1f4d7c5c。文件范围按主入口实际 input 顺序解析文件名，未将章节编号等同于数学验收。前18章准确原稿尚未找到。

| 章号 | 主稿文件 | Git blob | 字节数 |
|---|---|---|---:|
| 19 | [19_local_parameters.tex](chapters/19_local_parameters.tex) | `612e15c50f1dad0d4491a7f1f2dfec46f8224259` | 8720 |
| 20 | [20_frobenius_compatibility.tex](chapters/20_frobenius_compatibility.tex) | `b9e6d0def1249282b8c73049e907d6114d6e9acc` | 8446 |
| 21 | [21_satake_global_matching.tex](chapters/21_satake_global_matching.tex) | `4b7f9f3b0642e4cdf7d83fb19caa7d7822e9e2e2` | 9004 |
| 22 | [22_dependency_audit.tex](chapters/22_dependency_audit.tex) | `ac471e1cd4657f99b0c2d809c4ddedbd919e45e0` | 8140 |
| 23 | [23_padic_sparse_twists.tex](chapters/23_padic_sparse_twists.tex) | `fedd3273fb187efb3802a6c5ab41cbc6392b6375` | 5961 |
| 24 | [24_common_square_window.tex](chapters/24_common_square_window.tex) | `bb3b2d1929c94c58cbf472cdfd33b78c0bd3f853` | 5715 |
| 25 | [25_budget_rounding.tex](chapters/25_budget_rounding.tex) | `5945dcec636e8f9b6a2db7d72d1a6ae8df34dded` | 8679 |
| 26 | [26_h2_recovery.tex](chapters/26_h2_recovery.tex) | `e7972b7021f6ee53a7fbc22e4742a81bbf166d12` | 7838 |
| 27 | [27_odd_parity_split.tex](chapters/27_odd_parity_split.tex) | `b77992afc875a695811031d0256cd45dbf2504aa` | 5833 |
| 28 | [28_total_budget_and_audit.tex](chapters/28_total_budget_and_audit.tex) | `e9fede0e588dc92cec4c9dd6fc63e7d50246958e` | 6074 |
| 29 | [29_conductor_budget.tex](chapters/29_conductor_budget.tex) | `d7e7881732a321a6c8224667c5312e36d804bed7` | 5082 |
| 30 | [30_auxiliary_prime_pair.tex](chapters/30_auxiliary_prime_pair.tex) | `2dbe94a6ba66e72e4e68daa7d802bae6f3fcd54b` | 5904 |
| 31 | [31_odd_minus_global.tex](chapters/31_odd_minus_global.tex) | `58a0dc2bb5d15e2459a912ef07e1be2adeeb0630` | 9588 |
| 32 | [32_odd_plus_exceptional.tex](chapters/32_odd_plus_exceptional.tex) | `9d06b5749cb37b1a2282abed0722812ef7f55584` | 5764 |
| 33 | [33_square_threehalf_transport.tex](chapters/33_square_threehalf_transport.tex) | `dc08620ce7772f18089e5f7041898704be3861dd` | 4570 |
| 34 | [34_jacobi_continuum.tex](chapters/34_jacobi_continuum.tex) | `149c3bf85e2974235b391915b0747d1b996c8870` | 6404 |
| 35 | [35_zero_density_injection.tex](chapters/35_zero_density_injection.tex) | `d1622e9a74ffd015488f6957eeddf3bf8bbf5579` | 5590 |
| 36 | [36_ap_exceptional_main.tex](chapters/36_ap_exceptional_main.tex) | `58f536d54aa92b3530ad7fd16105408cb0425fdb` | 4707 |
| 37 | [37_two_stage_smooth_G.tex](chapters/37_two_stage_smooth_G.tex) | `4d2656c416fb4e250b04f3d6f958cd0c05a4aa56` | 6362 |
| 38 | [38_perron_residues.tex](chapters/38_perron_residues.tex) | `2648a9bf785fa7fe426a1abb16f6934e2926eff2` | 5486 |
| 39 | [39_desmoothing.tex](chapters/39_desmoothing.tex) | `d577eb907a1a085ffa49c6dc4c9c72eb72c9345c` | 5453 |
| 40 | [40_exceptional_zero_weights.tex](chapters/40_exceptional_zero_weights.tex) | `e928ef3cbb6f6048a77cfbfa9b08d0e5b4ebce40` | 6036 |
| 41 | [41_abel_relative_ap.tex](chapters/41_abel_relative_ap.tex) | `0ad6e5ca583c3adeae5e2501697ae7d4835f0ec8` | 7893 |
| 42 | [42_avoid_zeros.tex](chapters/42_avoid_zeros.tex) | `5db20acdbe9f407d125433a3246ec8dae43e708e` | 5238 |
| 43 | [43_local_logderivative.tex](chapters/43_local_logderivative.tex) | `1262bde88bd6938cfc1c07c9ed72154ebe186e67` | 4972 |
| 44 | [44_safe_contour_bounds.tex](chapters/44_safe_contour_bounds.tex) | `ef741b4a923be2ddb188ef20c5fd19ba1b2bac78` | 4903 |
| 45 | [45_contour_error.tex](chapters/45_contour_error.tex) | `d1b21bc85b1789b2fc4ec40e42164a1453f76cd0` | 4651 |
| 46 | [46_far_modulus_budget.tex](chapters/46_far_modulus_budget.tex) | `d741b87f9097777a42d825af9f1eec2ef3a22fd5` | 5897 |
| 47 | [47_near_far_glue.tex](chapters/47_near_far_glue.tex) | `7231f3edcc617f8026d3df71ec804ec221251bf4` | 5315 |
| 48 | [48_separated_density_weight.tex](chapters/48_separated_density_weight.tex) | `9b9d8df03613b332bbaf2504917c4cd03cd253ed` | 5787 |
| 49 | [49_dh_eta_recovery.tex](chapters/49_dh_eta_recovery.tex) | `2c90605b0e5a21b093cc769e670a3520bbcbc58c` | 6569 |
| 50 | [50_zero_sum_bridge.tex](chapters/50_zero_sum_bridge.tex) | `c7904cf5c097edcfec3ae48ce716b38aa0769322` | 5422 |
| 51 | [51_siegel_gap_ineffective.tex](chapters/51_siegel_gap_ineffective.tex) | `b48632beb046ac7565515a73a61e355ab129de48` | 4185 |
| 52 | [52_gram_mobius.tex](chapters/52_gram_mobius.tex) | `750cb91a7867aa394bc8fbf95b76b1b53a175277` | 4203 |
| 53 | [53_periodic_gram.tex](chapters/53_periodic_gram.tex) | `e76c6238c06461d80338c3464b058ee2f86b1b3d` | 6659 |
| 54 | [54_two_zero_detectors.tex](chapters/54_two_zero_detectors.tex) | `4ef6f15fad4bbec79507816270307906a35fef56` | 5520 |
| 55 | [55_reconstruct_log_density.tex](chapters/55_reconstruct_log_density.tex) | `078a8217fe67429ffb9a35fa1372a65f572c93a2` | 6107 |
| 56 | [56_two_real_exclusion.tex](chapters/56_two_real_exclusion.tex) | `6f3402b8ab87b8c55027e6b3391a5723acfee0a9` | 4691 |
| 57 | [57_lean_density_audit.tex](chapters/57_lean_density_audit.tex) | `4241231c5969a5867824d989f26f9302f4f4dd89` | 4863 |
| 58 | [58_lean_dh_source_audit.tex](chapters/58_lean_dh_source_audit.tex) | `8f97ef5978d526001d23b48fa05a9e0e04d087a1` | 5829 |
| 59 | [59_lean_detector_parameters.tex](chapters/59_lean_detector_parameters.tex) | `23972cbbe2a43305df61c0f07cfc1ade63fc39c0` | 5495 |
| 60 | [60_turan_complete_finite_proof.tex](chapters/60_turan_complete_finite_proof.tex) | `42c0414b95b02671bf97417fb723fae52a295fb3` | 8451 |
| 61 | [61_dh_positive_dominant.tex](chapters/61_dh_positive_dominant.tex) | `99761460e2a7c7072d71146f8501df23103266a0` | 5163 |
| 62 | [62_lean_dh_local_regular.tex](chapters/62_lean_dh_local_regular.tex) | `896619b4b70be228d621294dbcadfcedea565d4f` | 5952 |
| 63 | [63_lean_dh_inequality_interface.tex](chapters/63_lean_dh_inequality_interface.tex) | `2ae6d49b62e4510cc0e2d72c29886991d659c82b` | 6307 |
| 64 | [64_dh_hyperbola_400.tex](chapters/64_dh_hyperbola_400.tex) | `f1deeceba7299f6dbb0ceb7ea4f31fb8f77fc261` | 7985 |
| 65 | [65_DHPrime_complete_assembly.tex](chapters/65_DHPrime_complete_assembly.tex) | `411a6d80b45a352026975fdcb86a40ddafc0de82` | 9406 |
| 66 | [66_Jensen_landau_zero_count.tex](chapters/66_Jensen_landau_zero_count.tex) | `3d5388050d97c9a870f3f72db8029568ebe169d9` | 4703 |
| 67 | [67_LandauLocal_full_72.tex](chapters/67_LandauLocal_full_72.tex) | `0873a0909fccf414a9ffef8e7a6c1f4fbc6529f2` | 8104 |
| 68 | [68_DHLocal_complete_source_math.tex](chapters/68_DHLocal_complete_source_math.tex) | `cf10e5d984d7781dc492873ef21c9c14d46c746b` | 8905 |
| 69 | [69_DHIneqF_multiset_full.tex](chapters/69_DHIneqF_multiset_full.tex) | `be4ab21f935a5c5d4f251b3d93fe45a119c35290` | 10477 |
| 70 | [70_DH_finish_type_B3_constants.tex](chapters/70_DH_finish_type_B3_constants.tex) | `31ca52b58dba9be6952fc58e6b2570bde4aff5c4` | 5595 |
| 71 | [71_DH_turan_near_far_finite.tex](chapters/71_DH_turan_near_far_finite.tex) | `fdffb9ba945fd63da82cf4c91a69e7e13d88da3a` | 5151 |
| 72 | [72_DH_NormUSum_core2_complete.tex](chapters/72_DH_NormUSum_core2_complete.tex) | `ea8a6363e66f57debac6f6fae777bdf002b6a4e9` | 7994 |
| 73 | [73_DH_final_B3_assembly.tex](chapters/73_DH_final_B3_assembly.tex) | `ffc79a4774d97ad90e6f6e63f73ec26b54e1767c` | 6912 |
| 74 | [74_ExcBoundOf_siegel_derivative.tex](chapters/74_ExcBoundOf_siegel_derivative.tex) | `d1552b1602be493810d08b3ffa8f34edbfa8f556` | 4716 |
| 75 | [75_ZFRDirichlet_six_input.tex](chapters/75_ZFRDirichlet_six_input.tex) | `ef60812fbc13840cff8f1e84cf9f9db3e6269ae0` | 5243 |
| 76 | [76_ZeroSum_density_normalization.tex](chapters/76_ZeroSum_density_normalization.tex) | `6bfc9e492841c9f80eee438e2002a27bff3423ec` | 4870 |
| 77 | [77_ZeroSum_parity_multiplicity.tex](chapters/77_ZeroSum_parity_multiplicity.tex) | `3935bea63a871b0d1308aa22593458c18056b81b` | 4106 |
| 78 | [78_ZeroSum_outer_exceptional_weight.tex](chapters/78_ZeroSum_outer_exceptional_weight.tex) | `5904beeb50eced8ebfed1f88d0aa4501ef6bc69f` | 8597 |
| 79 | [79_ZeroSum_level_exponential.tex](chapters/79_ZeroSum_level_exponential.tex) | `cd8c81335627a9e1cad478d46dfd08448c7f86e7` | 3978 |
| 80 | [80_ZeroSum_core_complete_levels.tex](chapters/80_ZeroSum_core_complete_levels.tex) | `2ff3f0bb4e2fd67e283ae1d1a18de6d91fd41741` | 7983 |
| 81 | [81_PsiRelA_near_range.tex](chapters/81_PsiRelA_near_range.tex) | `235ecac4b48f0fe52c60c2a722ceb39ada98c4c5` | 5107 |
| 82 | [82_PNTGlue_two_ranges.tex](chapters/82_PNTGlue_two_ranges.tex) | `498c5f17f6bbe4ff106d67a5f6456d49aeeb11ac` | 3313 |
| 83 | [83_Abel_log_psi_to_prime.tex](chapters/83_Abel_log_psi_to_prime.tex) | `fac32841e0e012b5d5fb1977bdb67b3731033d5c` | 6253 |
| 84 | [84_pi_core_relative_error.tex](chapters/84_pi_core_relative_error.tex) | `cfc9263fb318115115de4d6a796d69cd8fd10f42` | 7420 |
| 85 | [85_PNTSharp_Lean_exact.tex](chapters/85_PNTSharp_Lean_exact.tex) | `04cfe136d07cd7a59e14693c23e362acdb80496f` | 6105 |
| 86 | [86_PNTPiA_orthogonality_primepowers.tex](chapters/86_PNTPiA_orthogonality_primepowers.tex) | `c385e1b5c00444a08dc572f197e6b795d7de7273` | 5019 |
| 87 | [87_PNTBAsm_far_weight_budget.tex](chapters/87_PNTBAsm_far_weight_budget.tex) | `cfdc11f9921c4bd815fd0e4ee977d536838c0fe0` | 4552 |
| 88 | [88_PNTBAsmA_num_main.tex](chapters/88_PNTBAsmA_num_main.tex) | `ddef369fad8641d20d5a6b17c950e9f6dcafaea2` | 3203 |
| 89 | [89_PNTBAsmB_exceptional_character.tex](chapters/89_PNTBAsmB_exceptional_character.tex) | `f3df2fabb6dd3f7d076ba21a45765a9467698f3b` | 4873 |
| 90 | [90_PNTExplPick_finite_avoidance.tex](chapters/90_PNTExplPick_finite_avoidance.tex) | `c1eaf40c2aa787413b9750b9ffb7634fb81df74e` | 4397 |
| 91 | [91_PNTExplBox_local_to_global.tex](chapters/91_PNTExplBox_local_to_global.tex) | `bb0ac468b21678c42c1bdeca7d8edd5b28c6c67c` | 4589 |
| 92 | [92_PNTExplLocL_growth_landau.tex](chapters/92_PNTExplLocL_growth_landau.tex) | `50b4ec47153853bcd2939c6c456cdd7db2e19749` | 6066 |
| 93 | [93_PNTExplRectF_analytic_residues.tex](chapters/93_PNTExplRectF_analytic_residues.tex) | `d3a0cc7b4dbce97d6880e67017142bed42ff028e` | 5963 |
| 94 | [94_PNTExplMain_explicitS_assembly.tex](chapters/94_PNTExplMain_explicitS_assembly.tex) | `17639ae7ac03ff8e764c4646243014a36665f467` | 5881 |
| 95 | [95_PNTExplLF_growth_inverse_right.tex](chapters/95_PNTExplLF_growth_inverse_right.tex) | `9b39061ff01e7d826e6891d079049bfd43cdd863` | 3652 |
| 96 | [96_PNTExplLF_nonvanishing_line_one.tex](chapters/96_PNTExplLF_nonvanishing_line_one.tex) | `7cf4e4e8d42c1f43fd3f683f6728f9f520aa6cec` | 3790 |
| 97 | [97_PNTExplLoc_multiplicity_landau.tex](chapters/97_PNTExplLoc_multiplicity_landau.tex) | `cfe80c3eebe3127facaf3e0210bb868112162f6b` | 3451 |
| 98 | [98_PerronChi_fourier_mellin.tex](chapters/98_PerronChi_fourier_mellin.tex) | `61c51590a218c6785e34727446fc5cb3ccbc0a81` | 3232 |
| 99 | [99_ZeroDetectionSecond_exact.tex](chapters/99_ZeroDetectionSecond_exact.tex) | `58510e400a54ee01d86b8c7fd6dd51d27eab8cf2` | 2008 |
| 100 | [100_ZeroDetectionFirst_double_cutoff.tex](chapters/100_ZeroDetectionFirst_double_cutoff.tex) | `614676243cffe8aa5188a5d16497cad0bfb8d5a7` | 2715 |
| 101 | [101_PNTDensBlock_exact_absorption.tex](chapters/101_PNTDensBlock_exact_absorption.tex) | `dd08fdc1e6d40ade078470bf7889a4c213f6b68c` | 3713 |
| 102 | [102_PNTDens_counts_assembly.tex](chapters/102_PNTDens_counts_assembly.tex) | `70d99c6f1b8c776f5d8e81da0a74e03bab28045c` | 3141 |
| 103 | [103_ZFR_local_positivity.tex](chapters/103_ZFR_local_positivity.tex) | `8c43811416a93633f7f1465ab40aab6e2700b65b` | 3079 |
| 104 | [104_ZFR_complex_large_height.tex](chapters/104_ZFR_complex_large_height.tex) | `9f30258df066d4e4674b6178902593289cf833d7` | 2076 |
| 105 | [105_ZFR_small_two_real.tex](chapters/105_ZFR_small_two_real.tex) | `52d7db63c07d591915a5f9b88c41bdd01be06c10` | 2005 |
| 106 | [106_ZFR_zeta_assembly.tex](chapters/106_ZFR_zeta_assembly.tex) | `745d3a8f87bbee6e849d4b626af3e2d20511e8fd` | 2645 |
| 107 | [107_Siegel_Bq_taylor_key.tex](chapters/107_Siegel_Bq_taylor_key.tex) | `d553c5ba8c1ed726782dedc5b626676f3dd6fbcf` | 3338 |
| 108 | [108_Siegel_two_branches.tex](chapters/108_Siegel_two_branches.tex) | `fc236efc15c0ec303d07c01219087303ce6c80c1` | 3549 |
| 109 | [109_LDerivNearOne_excBound.tex](chapters/109_LDerivNearOne_excBound.tex) | `832a89450eba4937bb81a193240ba7cc83a14f0b` | 1753 |
| 110 | [110_LogDerivRegionChi_exceptional.tex](chapters/110_LogDerivRegionChi_exceptional.tex) | `5a978db87d876e9a48ad6f558c6da240d863e87a` | 2673 |
| 111 | [111_SmoothChi_GzPNT_contour.tex](chapters/111_SmoothChi_GzPNT_contour.tex) | `c8448b206519f0fc633be395f01962ba09e359ee` | 3531 |
| 112 | [112_PsiChiBound_desmoothing.tex](chapters/112_PsiChiBound_desmoothing.tex) | `94dad54adff3eee4d90729100cebc8a2fea34d29` | 2883 |
| 113 | [113_SiegelWalfisz_char_AP.tex](chapters/113_SiegelWalfisz_char_AP.tex) | `15255e2e2b4ae01a570715b43095fe2b5f43603b` | 2216 |
| 114 | [114_PNTEOf_near_range.tex](chapters/114_PNTEOf_near_range.tex) | `8e760353d3d3f006c9c9dd1c8f9732879d8230ee` | 2487 |
| 115 | [115_DH_ZeroSum_interface.tex](chapters/115_DH_ZeroSum_interface.tex) | `8154ae7334df1f7a70f0b1bbc0271309124f296b` | 3172 |
| 116 | [116_PNTFinal_relative_assembly.tex](chapters/116_PNTFinal_relative_assembly.tex) | `167ecad464b700b597ee9d70a7546f107afba78d` | 3087 |
| 117 | [117_Jacobi_population_active_zero.tex](chapters/117_Jacobi_population_active_zero.tex) | `24ea4e8061361769358943cd1d49c4490c0cba36` | 3795 |
| 118 | [118_Jacobi_cross_exception.tex](chapters/118_Jacobi_cross_exception.tex) | `1dbb0058d6f3200c8245c502b406018ef0064b62` | 3532 |
| 119 | [119_Jacobi_mean_square.tex](chapters/119_Jacobi_mean_square.tex) | `fd46bf5a50eddff1c866857840e1e5204df648cb` | 3413 |
| 120 | [120_PrimePair_CRT_GFiniteSplit.tex](chapters/120_PrimePair_CRT_GFiniteSplit.tex) | `bf196f61378c17c2e8184d834fa6ae08b28ed1d5` | 2361 |
| 121 | [121_BoxCount_varying_conductors.tex](chapters/121_BoxCount_varying_conductors.tex) | `09c398bc67c3b51289f1792b41b65c4a99b9274a` | 2308 |
| 122 | [122_BoxTail_logderivative_kernel.tex](chapters/122_BoxTail_logderivative_kernel.tex) | `0504538dc9ca89b4d6adc8d474999f4ffb1d5a2e` | 1886 |
| 123 | [123_BoxTail_contour_absorption.tex](chapters/123_BoxTail_contour_absorption.tex) | `ec83f66e7096e8b9a41c9eb38ae3e22ea9fe3160` | 1530 |
| 124 | [124_TwPrimitive_conductor.tex](chapters/124_TwPrimitive_conductor.tex) | `28451fae2ea241293748f3e99b066647f5773e2d` | 1864 |
| 125 | [125_PrimePair_six_twists.tex](chapters/125_PrimePair_six_twists.tex) | `5111806f3604a0f70180b3b6ff07e0f49facad13` | 2923 |
| 126 | [126_ThinIntegral_smoothing.tex](chapters/126_ThinIntegral_smoothing.tex) | `1156555847d8e0307a98137b9647ff03cc5ee9b6` | 2846 |
| 127 | [127_Ray_norm_congruence.tex](chapters/127_Ray_norm_congruence.tex) | `b21d4ec221e0bd7e4f21a95cfbc20678adbe2889` | 2692 |
| 128 | [128_Ray_exception_gap.tex](chapters/128_Ray_exception_gap.tex) | `acc7a891a9e896b6cadd8e7ae410a24c4dbca06d` | 2908 |
| 129 | [129_Ray_PNT_interval_reduction.tex](chapters/129_Ray_PNT_interval_reduction.tex) | `04ea4879637fb655718869095147f882c1b8a711` | 3464 |
| 130 | [130_Exponential_prime_selection.tex](chapters/130_Exponential_prime_selection.tex) | `e91adf8f96f664e196d53139809536898b43a3cc` | 2430 |
| 131 | [131_Reciprocal_short_interval.tex](chapters/131_Reciprocal_short_interval.tex) | `df4691673bc29be17ed46086b339961ba03b4c61` | 2294 |
| 132 | [132_Polynomial_prime_bound_signs.tex](chapters/132_Polynomial_prime_bound_signs.tex) | `d8f0061693a6a6c780a3e9be0c0266e25470d3eb` | 2613 |
| 133 | [133_Ray_TZ_specialization.tex](chapters/133_Ray_TZ_specialization.tex) | `ab39308abb847cf56162e011aa26e26e738ce09e` | 2055 |
| 134 | [134_Ray_exception_normalization.tex](chapters/134_Ray_exception_normalization.tex) | `4f44940a869ada85830a6d468c343b3a080ce483` | 1911 |
| 135 | [135_Ray_interval_final.tex](chapters/135_Ray_interval_final.tex) | `07041ba6ba53a5e8931cd4a641ab71b57d78f033` | 1860 |
| 136 | [136_Jacobi_common_cutoff.tex](chapters/136_Jacobi_common_cutoff.tex) | `8f0a59ffa1a3f0c4bad1da010825009b12329f93` | 2363 |
| 137 | [137_Jacobi_tail_window.tex](chapters/137_Jacobi_tail_window.tex) | `84c9bf570a894b9ae5043334f0490891985e8f5c` | 1757 |
| 138 | [138_PrimePair_continuous_window.tex](chapters/138_PrimePair_continuous_window.tex) | `f94adc56f5866c0bf901696b803589afe938508c` | 2842 |
| 139 | [139_Separated_packing_integer_count.tex](chapters/139_Separated_packing_integer_count.tex) | `df29d331c6021f845d0d5e705e68b899eb9a0ee6` | 2425 |
| 140 | [140_Gaussian_layer_cake.tex](chapters/140_Gaussian_layer_cake.tex) | `f7b64a38bdf76f3a031562d35b2fbf4f25bdec7a` | 2413 |
| 141 | [141_Fock_Parseval.tex](chapters/141_Fock_Parseval.tex) | `79f1e1b1484af507f02d03e1deb45b0e0b9a719e` | 2477 |
| 142 | [142_Weighted_block_Fourier_jets.tex](chapters/142_Weighted_block_Fourier_jets.tex) | `1dea3d53038847f982e434f46e419b82dd139e38` | 2368 |
| 143 | [143_Moduli_norm_index_budget.tex](chapters/143_Moduli_norm_index_budget.tex) | `8beb8acafb1befd77680553e2cf5cbeba03a55af` | 2485 |
| 144 | [144_Weighted_integral_real_characters.tex](chapters/144_Weighted_integral_real_characters.tex) | `1ed6b8523193eda609b869622a1c52ee10d15571` | 2753 |
| 145 | [145_Interlace_integer_separation.tex](chapters/145_Interlace_integer_separation.tex) | `c472c1ed5a898677a813d8aaeee17e1c18d3cba3` | 2329 |
| 146 | [146_Hook_row_factorial.tex](chapters/146_Hook_row_factorial.tex) | `9a80c7e769d2b823ab6ac1e33fd37b9174cdaa6a` | 1787 |
| 147 | [147_Hook_top_thin_bounds.tex](chapters/147_Hook_top_thin_bounds.tex) | `38e37dcddbce3c42c85cadbe939719f67e44a8ac` | 1713 |
| 148 | [148_Mean_log_norm_twist.tex](chapters/148_Mean_log_norm_twist.tex) | `62f18900e192c9137028e2b05d41c6bd81b652ab` | 2078 |
| 149 | [149_PropZi_assembly.tex](chapters/149_PropZi_assembly.tex) | `42d89d73f5e3b8d4ecd39a1602d74610c004aed1` | 1946 |
| 150 | [150_PropZii_iii_tail.tex](chapters/150_PropZii_iii_tail.tex) | `f9a3d2a663bcdc6a3243e4691859d226b5e2f260` | 2712 |
| 151 | [151_Layout_interlace_balance.tex](chapters/151_Layout_interlace_balance.tex) | `a2569506f826e081fadd095a41fc1c5bb1be70d4` | 1809 |
| 152 | [152_Layout_partition_degree.tex](chapters/152_Layout_partition_degree.tex) | `d531763ff7e956c6b3700bc62122a0973b63ae41` | 1693 |
| 153 | [153_Layout_special_positions_columns.tex](chapters/153_Layout_special_positions_columns.tex) | `ebb2568dfd12823fb3035e1545f58309e8b93f2a` | 2118 |
| 154 | [154_Separant_integral_norm.tex](chapters/154_Separant_integral_norm.tex) | `9b3e4f05c29fe8213afd9367495bc9d917542d5e` | 1947 |
| 155 | [155_PropU_explicit_hook.tex](chapters/155_PropU_explicit_hook.tex) | `f50c626f8b2b50dd04ff3029b46a984cc53a6c68` | 2212 |
| 156 | [156_Exterior_Gram_explicit_slopes.tex](chapters/156_Exterior_Gram_explicit_slopes.tex) | `b0fa7b76e8a2d1424fc78c7fc51494c15f161d6d` | 3167 |
| 157—164 | [157_164_integrality_theta_weil_spectral.tex](chapters/157_164_integrality_theta_weil_spectral.tex) | `47ab9f82b36abc7284756426c6428336f8e2465f` | 11989 |
| 165—172 | [165_172_local_weil_adelic_theta.tex](chapters/165_172_local_weil_adelic_theta.tex) | `cb585ccb7559d5fc170a86388957c0aef6c2573f` | 12196 |
| 173—180 | [173_180_dyadic_global_weil_theta.tex](chapters/173_180_dyadic_global_weil_theta.tex) | `051bcb7391c670bafdabf41d1336db1b9f2a4f81` | 16902 |
| 181—188 | [181_188_heisenberg_metaplectic_theta.tex](chapters/181_188_heisenberg_metaplectic_theta.tex) | `1a76a291c8ac286c1f91c574614785b75346e154` | 15606 |
| 189—196 | [189_196_siegel_reduction_density.tex](chapters/189_196_siegel_reduction_density.tex) | `b1015baf43f9df2bccde5c691603793877660f80` | 19641 |
| 197—204 | [197_204_gram_fibres_orbits_tamagawa.tex](chapters/197_204_gram_fibres_orbits_tamagawa.tex) | `4ae48bab871536538a06cecf7cd82fe0eaa7d995` | 26440 |
| 205—212 | [205_212_null_gram_density_boundary_audit.tex](chapters/205_212_null_gram_density_boundary_audit.tex) | `6a344dc632a8d6b7d2404a15bfcb7bae17d8d828` | 17870 |
| 213—220 | [213_220_mass_normalization_prime_choice.tex](chapters/213_220_mass_normalization_prime_choice.tex) | `39c7cad18b609f0b1e26bdef3e7fd549ecfe716a` | 18241 |
| 221—228 | [221_228_cyclotomic_exclusions_residual_irreducibility.tex](chapters/221_228_cyclotomic_exclusions_residual_irreducibility.tex) | `c308f5511b439c49368a73466baba3c5120cc344` | 15645 |
| 229—236 | [229_236_good_label_mass_terminal_dependencies.tex](chapters/229_236_good_label_mass_terminal_dependencies.tex) | `7d6ccf5b7d6a614d8fcf17060df1cb9508b3b777` | 14171 |
| 237—244 | [237_244_level_projectors_root_exchange_bad_share.tex](chapters/237_244_level_projectors_root_exchange_bad_share.tex) | `05386c6943ecbe3ccea3b3580c2a70d601b1572a` | 16696 |
| 245—252 | [245_252_green_series_definite_trace_tame_labels.tex](chapters/245_252_green_series_definite_trace_tame_labels.tex) | `7262994d1b5e7d95612a26dba637c0e5bca5938e` | 20940 |
| 253—260 | [253_260_artin_kummer_depthzero_residual.tex](chapters/253_260_artin_kummer_depthzero_residual.tex) | `26ae5eef98f420d9378e561b4a2628b3e664857d` | 16444 |
| 261—268 | [261_268_restricted_llc_residual_admissibility.tex](chapters/261_268_restricted_llc_residual_admissibility.tex) | `2b960f303830cf8ac865e3227d129aee817b5c68` | 19827 |
| 269—276 | [269_276_triple_guards_theta_nonvan_geometry.tex](chapters/269_276_triple_guards_theta_nonvan_geometry.tex) | `cec5bf35869994495bba5f14e96637215b57ddb7` | 19352 |
| 277—284 | [277_284_rallis_bump_lefschetz_trace_limit.tex](chapters/277_284_rallis_bump_lefschetz_trace_limit.tex) | `fa2e6dc41c92778d3f1fc5ed5aaaf7261fb41e32` | 20925 |
| 285—292 | [285_292_seed_congruence_closure_unfolding.tex](chapters/285_292_seed_congruence_closure_unfolding.tex) | `29d8181c9a41d9432e5a129d95ad85a963da1106` | 19041 |
| 293—300 | [293_300_divisor_corners_densegen_weight_towers.tex](chapters/293_300_divisor_corners_densegen_weight_towers.tex) | `d929c834638a9a0b103d028e8faf8958ec44b1ca` | 16191 |
| 301—308 | [301_308_divisor_key_lie_spectrum_countgen.tex](chapters/301_308_divisor_key_lie_spectrum_countgen.tex) | `26ba07122e9f824528cc7d41ee40e40a9436d03b` | 18949 |
| 309—316 | [309_316_hodge_tate_cocharacter_plancherel_level_count.tex](chapters/309_316_hodge_tate_cocharacter_plancherel_level_count.tex) | `42480577d7a56716de753c8727789f876e5acb30` | 14890 |
| 317—324 | [317_324_weight_families_lattice_cover_bk_compat.tex](chapters/317_324_weight_families_lattice_cover_bk_compat.tex) | `603c8a35a31527dba6ea9dc4371f76324d7ec0ce` | 19496 |
| 325—332 | [325_332_bk_period_integrality_link_comparison.tex](chapters/325_332_bk_period_integrality_link_comparison.tex) | `cc4d6c956164f69238566b530be78422b6dfa97a` | 18979 |
| 333—340 | [333_340_bk_height_etale_lattice_frobenius_section.tex](chapters/333_340_bk_height_etale_lattice_frobenius_section.tex) | `303f3a8cd4591579fb0da9c10bd7fc07d7d05242` | 19537 |
| 341—348 | [341_348_bk_coefficient_descent_common_lattice_seed.tex](chapters/341_348_bk_coefficient_descent_common_lattice_seed.tex) | `03a52484e307fc63005f3e9f0f32132a73066c92` | 17728 |
| 349—356 | [349_356_bk_valuation_points_fixflat_disc_invariant_lift.tex](chapters/349_356_bk_valuation_points_fixflat_disc_invariant_lift.tex) | `79fad616506d484dd05ce6bf97d71b4412ab3df3` | 17183 |
| 357—364 | [357_364_bk_topbasis_disc_division_initial_beta.tex](chapters/357_364_bk_topbasis_disc_division_initial_beta.tex) | `3615208cea7544480a75dfeea546235717eebce2` | 14987 |
| 365—372 | [365_372_bk_rational_columns_wseed_hodge_operator.tex](chapters/365_372_bk_rational_columns_wseed_hodge_operator.tex) | `e8724443b5f379238611816271c5b84b8126726c` | 13811 |
| 373—380 | [373_380_witt_gauss_semistable_log_period_assembly.tex](chapters/373_380_witt_gauss_semistable_log_period_assembly.tex) | `f215b192bd824d18bad56e0fdd8719d0c679749f` | 17956 |
| 381—388 | [381_388_kummer_regular_prism_lattice_oe_descent.tex](chapters/381_388_kummer_regular_prism_lattice_oe_descent.tex) | `327f65573e63b0c96ae2a676558f3b650cfed787` | 18228 |
| 389—396 | [389_396_ax_sen_tate_fontaine_acris_comparison.tex](chapters/389_396_ax_sen_tate_fontaine_acris_comparison.tex) | `403e219ab500eda71d675bb731075d98119f6fc0` | 18849 |
| 397—404 | [397_404_acris_injection_fundamental_sequence_inertia.tex](chapters/397_404_acris_injection_fundamental_sequence_inertia.tex) | `75693ba3c7090b648defe58811750faca01053b0` | 18586 |
| 405—412 | [405_412_fontaine_theta_log_unit_period_foundations.tex](chapters/405_412_fontaine_theta_log_unit_period_foundations.tex) | `69c1064803e8e4ae83b217b1ec0c546e6f331866` | 16603 |
| 413—420 | [413_420_fontaine_core_sections_phi_surjectivity_derham_span.tex](chapters/413_420_fontaine_core_sections_phi_surjectivity_derham_span.tex) | `f504d0c7af22c95314a07745c0be4bd969b0c075` | 17109 |
| 421—428 | [421_428_geoone_flags_pack_htrich_realization.tex](chapters/421_428_geoone_flags_pack_htrich_realization.tex) | `c5558eadc88331024cd272f3b0ae80d20c59a120` | 14241 |
| 429—436 | [429_436_etale_core_ht_matrix_spectral_extraction.tex](chapters/429_436_etale_core_ht_matrix_spectral_extraction.tex) | `2466990f1b0ca59ea08a33d1aaa1e579fb19173b` | 11367 |
| 437—444 | [437_444_htbij_rank_diagonal_cup_retract.tex](chapters/437_444_htbij_rank_diagonal_cup_retract.tex) | `f2275c721f90df636be70ed31fb9fcda7e60068d` | 11650 |
| 445—452 | [445_452_ht_injection_lifts_period_pairing.tex](chapters/445_452_ht_injection_lifts_period_pairing.tex) | `848fb34e85a36eebe1a56080c9f2211d4a073cbc` | 12175 |
| 453—460 | [453_460_rees_chern_residue_jump_transport.tex](chapters/453_460_rees_chern_residue_jump_transport.tex) | `6166f6a6e9a107a972b17d06ca1276679528b148` | 14165 |
| 461—468 | [461_468_filtered_residue_trace_jump_weights.tex](chapters/461_468_filtered_residue_trace_jump_weights.tex) | `4ec799ef5368dfb22c26b96595240b508de13f89` | 14613 |
| 469—476 | [469_476_trace_dvr_ht_symbols_tate_conjugation.tex](chapters/469_476_trace_dvr_ht_symbols_tate_conjugation.tex) | `c80a57c447cdafae2159beadee0ed022fdcfead7` | 13207 |
| 477—484 | [477_484_ax_cyclotomic_filtered_comparison.tex](chapters/477_484_ax_cyclotomic_filtered_comparison.tex) | `4b531c4ce3294975ec1d53069fd7f9cbf3924c32` | 12282 |
| 485—492 | [485_492_derham_span_etale_duality_diagonal.tex](chapters/485_492_derham_span_etale_duality_diagonal.tex) | `9a96f5d88c45eb2377c06ed835eb8f30b5660ab2` | 12841 |
| 493—500 | [493_500_gysin_trace_projective_etside.tex](chapters/493_500_gysin_trace_projective_etside.tex) | `565f023a4a3541a6bb918e982cdd34c78b5a0180` | 13647 |
| 501—508 | [501_508_geometric_components_relative_hodge_kill.tex](chapters/501_508_geometric_components_relative_hodge_kill.tex) | `0aad00f65245d6ef3841316069d0c44eeac416f5` | 14312 |
| 509—516 | [509_516_cover_descent_relative_dlog_terminal_audit.tex](chapters/509_516_cover_descent_relative_dlog_terminal_audit.tex) | `7e5876e50e7ed2d12782df805b7ff0fa1bf7ca12` | 14166 |
| 517—524 | [517_524_stable_siegel_weil_euler_theta.tex](chapters/517_524_stable_siegel_weil_euler_theta.tex) | `4d132771bbc3be903080fa19c685aaef7a449ca8` | 13681 |
| 525—532 | [525_532_local_density_equal_rank_correction.tex](chapters/525_532_local_density_equal_rank_correction.tex) | `ee0f5a376110928b5e656285ece0ca0b7d50540c` | 14856 |
| 533—540 | [533_540_sharp_counts_lambda_global_assembly.tex](chapters/533_540_sharp_counts_lambda_global_assembly.tex) | `6d7ddbfa6ed57077b485bf05b98728fec8025952` | 14281 |
| 541—548 | [541_548_arithmetic_counts_simultaneous_window.tex](chapters/541_548_arithmetic_counts_simultaneous_window.tex) | `27b0be84f3eaa9f18ec25b7998bfb5b4ec871d77` | 15098 |
| 549—556 | [549_556_prime_pairs_selmer_supply_corgk.tex](chapters/549_556_prime_pairs_selmer_supply_corgk.tex) | `70fba796c7595f4b1e4366bbb3d445495fe75e38` | 14657 |
| 557—564 | [557_564_analytic_bad_sets_selmer_landau_window.tex](chapters/557_564_analytic_bad_sets_selmer_landau_window.tex) | `f8e551663e5b26201f84e44100bb978a8625d526` | 13824 |
| 565—572 | [565_572_zero_detection_landau_pole_kernels.tex](chapters/565_572_zero_detection_landau_pole_kernels.tex) | `1f8dbe3808ec08dfbb5a2d1db11e6403247f1934` | 14260 |
| 573—580 | [573_580_mellin_regularization_topg_links.tex](chapters/573_580_mellin_regularization_topg_links.tex) | `14b5cfc9aba3181c8c8ffdd7ace3339c4755fb3b` | 13503 |
| 581—588 | [581_588_character_balance_size_division_links.tex](chapters/581_588_character_balance_size_division_links.tex) | `348fbe5d1b0dacba0a99b9b9a987873cbf2c8560` | 13822 |
| 589—596 | [589_596_size_terms_strong_trace_lattice_rounding.tex](chapters/589_596_size_terms_strong_trace_lattice_rounding.tex) | `8f2c0f13544f92ba1385bacb1c59e1465fb73892` | 12952 |
| 597—604 | [597_604_frame_trace_ideal_twists_fourier.tex](chapters/597_604_frame_trace_ideal_twists_fourier.tex) | `b2433db238ec655b655b603df467b9e3aed2b341` | 12344 |
| 605—612 | [605_612_ramification_compression_hn_valuations.tex](chapters/605_612_ramification_compression_hn_valuations.tex) | `a8ba20d8393f886e0605d3858e0fcbcd2409e08e` | 13320 |
| 613—620 | [613_620_frame_corank_hn_slope_bessel.tex](chapters/613_620_frame_corank_hn_slope_bessel.tex) | `7c83b8711486a67a1632d002a04e8c9f97962d51` | 11847 |
| 621—628 | [621_628_lattice_supermod_hn_polygon_twist.tex](chapters/621_628_lattice_supermod_hn_polygon_twist.tex) | `86a7d97b8a393635a3aa5b13bdb3209d1edeb126` | 14086 |
| 629—636 | [629_636_minkowski_place_gram_bessel_joins.tex](chapters/629_636_minkowski_place_gram_bessel_joins.tex) | `346b926d318d8691d087211c1b77f401c49bea9d` | 14361 |
| 637—644 | [637_644_height_gram_image_column_dictionary.tex](chapters/637_644_height_gram_image_column_dictionary.tex) | `9cbe7dc6be8f3a435bbadd08ca8310de526c50a4` | 14235 |
| 645—652 | [645_652_equivariant_columns_poincare_l2.tex](chapters/645_652_equivariant_columns_poincare_l2.tex) | `d6144c234b593f6bdbd7ab071f6d992eea9053be` | 13658 |
| 653—660 | [653_660_double_coset_complex_bessel_unfold.tex](chapters/653_660_double_coset_complex_bessel_unfold.tex) | `9fee4697431b8fd97062a8c75e29c965ca9fe5b2` | 12420 |
| 661—668 | [661_668_measurable_representatives_bessel_interface.tex](chapters/661_668_measurable_representatives_bessel_interface.tex) | `849887a82a2a774c537b64bee66db9fcbc94361c` | 11833 |
| 669—676 | [669_676_adelic_topology_strict_fundamental_domains.tex](chapters/669_676_adelic_topology_strict_fundamental_domains.tex) | `cb2e9e6f609fe0f7511a5f9f12761469fe3658a1` | 13546 |
| 677—684 | [677_684_multiplicity_tau_compact_columns_weighted_unfold.tex](chapters/677_684_multiplicity_tau_compact_columns_weighted_unfold.tex) | `4a2e730f215548853e3ea97c809486b41d16c6cc` | 12276 |
| 685—692 | [685_692_weighted_unfold_multiplicity_sections.tex](chapters/685_692_weighted_unfold_multiplicity_sections.tex) | `e37feeb0d88f75101da84f4dbffc341d40cc63d8` | 13960 |
| 693—700 | [693_700_finite_levi_cayley_unipotent_lattice.tex](chapters/693_700_finite_levi_cayley_unipotent_lattice.tex) | `0b7481dcbfcaf1e2d5a8fef2b78b21a4a3b96f34` | 15734 |
| 701—708 | [701_708_integral_approximation_local_wu_decay.tex](chapters/701_708_integral_approximation_local_wu_decay.tex) | `b75044c7646de668c1d2bc3bc8361109166f94b0` | 10408 |

文件清单校验：207 个 input，207 个唯一文件，690 个连续编号，无缺号；此处尚未逐一解析每个文件的 chapter 命令及标签。


## 前1—18章原件检索记录（2026-11-24）

账户 jackxiang0329-source 可访问19个仓库的默认分支递归目录树全部完成文件名检索，均未截断；列举各仓库分支，另查数学讲义仓库唯一备份分支及9个数学相关归档快照（并非穷尽其他仓库全部历史提交与非默认分支）。组织级代码检索和关键词提交检索未找到前三批原件。当前可访问历史对话和文件库检索也未返回文件。

- main.tex 路径提交历史共105条，最早为第四批 57bdcb8fccaa1702fb28e6127ed9ebb21325a5ce（2026-11-23 08:43:42 UTC）；该树仅包含第19—22章；父提交 0d60b411d0847d94f15e7dd31716d27149231b81 尚无 grh-500p 工程。首次 README 明示前1—18章未迁入，且 QC17、compact 与本工程独立。
- 第五批提交 50214e9a480613a6d1fa390a7f4edf4e304ef12b 的 STATUS.md（blob db9bffa95968e3e1c8333743b14b987d834555ea）记录旧会话工作目录曾找到第三批的 主文件.tex、第二批新章节.tex、第三批新章节.tex，但未加入本子工程。该记录无原始文件哈希或可访问的完整路径，故不能恢复原文字节。
- compact/RH_Proof_74p_full.tex（blob c7982b61dc49eb22018d87dc51ead5ccf98abaa2）是独立分节讲义，不是已确认的18章原件，不能直接移入并改编号。
- 下一步从原始会话附件、用户保存的 TeX 工程 ZIP 或累计74页 PDF 找回。若只找回 PDF，重录应标为据 PDF 重建，不能声称字节级原件。现有690章及原稿编号不变，不伪造缺失章节。

 
## 统一合稿阶段02（v0.117）：前十八章重建并接入主稿

本轮已检查可访问本地工作目录及历史附件，未找到准确原始文件；无法扫描用户个人电脑。依用户授权，以现有正文第19章、固定 Lean 源及已归档的证明路线为依据重新编定18章。不是历史原件恢复，不声称还原原74页。新增唯一章节文件 [01_18_rebuilt.tex](chapters/01_18_rebuilt.tex)，blob 11946ca15afb77ac1216d83921f96f3f67bf179b，18606字节，与实际编译的原始片段哈希一致。主稿取消从18开始的章号重置，在旧首章前插入重建文件。校验208个唯一输入，文件名范围连续1—708。原207章节文件未修改。

| 新章 | 主题及对应位置 | 证明范围及状态 |
|---|---|---|
| 1 | Main.lean、Statements.lean | 五个终端命题及 H 的直接源码映射 |
| 2 | 第581、584章 | 有限正交的完整基础证明；实际 Artin 输入未证 |
| 3—4 | Main.lean 终端归约；ClaimStrip | Euler 乘积、本原化、函数方程及从 H 到其余四终端；H 未证 |
| 5—6 | 第126、565—580章 | 有限 Abel 恒等式、条件式尾积分及 Mellin 变换 |
| 7—8 | 第562—580章 | 正权极点留数、全局绝对界的充分性；单侧窗口判据仍以实际后文为准 |
| 9—10 | 第30、138、557—558章；QH.bad_share | 有限筛选及条件式变点均方；实际 MeanSq 待审 |
| 11 | 第559章；QH.count_bad_core | 坏素数到带导子特征的单射；实际 zero_density_box 待审 |
| 12—13 | 第22、24、583、564章 | 一般权稳定性、共同见证及反例；实际宿主供给待审 |
| 14—15 | 第23、26、554—561章 | DVR 行列式长度、正合列与有限自由扩张；真实上同调待审 |
| 16 | 第21、653—692章 | 正交投影与 Bessel 基础；实际 Theta 模型待审 |
| 17—18 | MainConclusion.lean；第19—22章 | 直接调用、几何及局部整体接口，明确待证输入 |

源码固定 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；本轮实际读取 Main.lean（dbd5db70bc11b35f18fa5751216ab335321e7bfc）、Statements.lean（1cd1bce93344065936b2b392b23306254e0785ef）、MainConclusion.lean（ee340012ab19713a8acfecf8adc6a331cbc2f1a4）及 MainTheoremsAll.lean（dfba1103254494332179b9c893fabe94ac6a45a1）。对应为命题层或直接调用，不声称逐行语义等价。经典文献已实际在线核对 NIST DLMF 25.15.4、25.15.5、25.4.1、25.6.1、5.2(i)（2026-11-24），在正文列精确超链接。新章内未将 H 作为无条件前提，无全局无循环保证；实际深层几何、解析供给及完整 Lean 内核重放未完成。独立专家未复核。

### 编译验收（仅重建前18章）
实际 XeLaTeX/latexmk 编译退出0，目录2页、正文18页，PDF 267009字节。18个编号章、18个定理类环境；日志未见 Missing character、Overfull、undefined 或 TeX 错误。pdffonts 中文字体 emb/sub/uni 均 yes，pdftotext 中文可提取，20页缩略渲染目视检查通过。测试入口采用相同 ctexbook 类型、字号和页边距，Noto CJK 字体及西文回退；测试入口不是完整 main.tex。测试 PDF SHA256 96c6a9fe58425557d9ad89409397dbda9ef2895132e6f969e6f6c37db905cfb3，日志 SHA256 b2e246e8e169f39386518ca0e400a460b31719b12c5157e8db2741a700db797a。完整 PDF 和日志通过对话交付，未上传二进制。全书实际编译仍需执行，不能据此前18章局部成功声称708章均通过。调整构建脚本的章号检查范围为1—708。贡献为重编基础、已知论证的中文整理、显式边界与源码对应；非声称新的无条件 GRH 证明。


## 统一合稿阶段03（v0.118）：第557、558、560、583、586章实质回填

基线 8ed0bb469752b60e4b81ee50027cdd245d5670ba；前18章已接入，编号1—708不变。本轮不新增任何正文章节或独立附录。修改 chapters/557_564_analytic_bad_sets_selmer_landau_window.tex（新 blob 43eeadfe02371a410ad3cc6d64f361c3430bb612）和 chapters/581_588_character_balance_size_division_links.tex（新 blob a65887e0598833026c4c5482f2ceceed56d0a677），各保留8个原编号章。旧版 v0.113、v0.115 证明保留在历史归档；正文557章统一给出 Chebyshev 与 Mertens 粗界、四个系数界、唯一例外项计数和均方参数吸收。第558章直接调用重建第10章的变化取样点证明，保留全窗口二进坏集估计；第560章安全常数+2改为已自证的+3，终端加法常数804改805；第583章补齐统一搬移常数4，权函数常数3继续保留；第586章使用明确常数4及既有指数吸收。原始19—708章除这两个文件外不动。

| Lean 对应 | 固定源码 blob（均为7cbf7a0） | 状态与纸面位置 |
|---|---|---|
| PrimeSetTwoBounds.lean：S、MeanSq、admitted | 45616f33334b6ef360b18a8e64c0eb325f9463b8 | 557—558 定义及全系数统一量词 |
| meanSqK.lean | 136f54f1321278b0ed23791fb2660ddd162bac97 | 557 参数与绝对常数，实际 twistK 前件开放 |
| MeanSqAbs.lean | 5879874cae411e438076e9971740635a7f56335e | 557 条件式有限展开，非乘法系数也允许 |
| SPsqLe.lean | 7a41c980223b08f9f1f556369276c013a38c8a78 | 557 显式 C3=216 |
| RRLe.lean | dd50c4c7c23183245ab6e2731e9695179e53e780 | 557 显式 C1=15 |
| SumCNLe.lean | 2e21f4236c446a72b47511ed280bfcd7d28cbca4 | 557 显式 C4=7 |
| MeanSquareHypWIff.lean | 0d25e5e062a1478f85f0115d7684eb9a6ff90f29 | soutPart、sP、RR 精确定义 |
| MSqJac.lean | aae22119484ea66d129aaa48e7b80e1c926aa500 | jacobi_class，二次互反及2补充律显式经典输入 |
| MSqPairs.lean | b719435fe6a773723586e6ad66ee2344c0f8c3be | pairs_one、pairs_r 的素数幂有序对计数 |
| MSqMain.lean | 511e72ceee15f466ad8900660fa432f42fa8ae7f | abs_pair_sum_eq，固定同余符号 |
| MSqDiagA.lean、MSqDiagB.lean | 28ec0cfe0667ef26b02dc98aa7f2df9000d29ea1、0984917ada268207610c9205ba74f4a2b13161f9 | C2=3 与素数尾和；替代纸面证明非原内核项 |
| BadShare.lean、LipschitzWeightAndMinimum.lean、GzLipschitz.lean | 见 v0.113、v0.115 已登记哈希 | 558、583、586，实际使用域及统一阈值 |

常数：C1=15（偶指数贡献15sqrt y，模数内贡献3w log y），C2=3，C3=216（18+54+144），C4=7；meanSqK 的五项吸收 C=6826。阈值先于 U,m0,a0,y,κ 选择，1600K log Y≤Y^(ε/6)、400K log Y≤sqrt Y 并保留 twistK 统一阈值。第560章使用 A(z)≤log z+3 不依赖未经展示的更强+2界。第583章 Cd=4，y,z≥1；形式本原值的模界来自有限陪集平均，真实 Artin 匹配不由此推出。引用：二次互反律与2补充律定位到固定源 MSqJac.lean 中 jacobiSym.quadratic_reciprocity 与 jacobiSym.at_two；未新增未经确认的外部文献编号。其他论证仅有限和、素因数分解、积分比较及几何级数。独立数学证明与条件式归约的贡献为中文重构和显式常数；非宣称发现 GRH 证明。全局循环、公理依赖、专家复核仍未验收。

局部编译：对5个实际新增/替换片段（cheb c2292f09c482afe6934e76b26e2aab2d3003aad4、coeff 52aac306eca0d73fb0f4564d1b3df7f92f9c3ebd、pairs 9ff46228f2d932339c617227b9f53a73aed86539、deriv d7e17b200773a8acda61d00fa2108b25b6e522db、block 29c008c69da173dcc8db0155a099a72d30954502）用相同文档类与中文字体做片段测试，实际 XeLaTeX 退出0，5页，中文 emb/sub/uni=yes，日志无 Missing character、Overfull、undefined、multiply-defined 或 TeX 错误，目视缩略图通过。测试入口使用交叉引用占位以检查语法，不是完整两章文件或全书。已将 Git blob 与实际编译片段哈希核对。主稿全部交叉引用与整本编译仍待真实运行；不得将局部编译称为全书通过。

未决：twistK 的增长模数 PNT 和例外整数控制、count_a、zero_density_box 的传递依赖、box_of_S 的轮廓估计及真实构造，仍是 PairGood 和 TopG 的关键输入。旧稿第211章反例尚未完成隔离。

### 文献与实际前文交叉引用补验
已实际在线核对 NIST DLMF §27.9，二次互反律公式27.9.3（https://dlmf.nist.gov/27.9.E3）、2补充律公式27.9.2（https://dlmf.nist.gov/27.9.E2），正文已补链接。更新后的均方展开片段 blob 22aaf462b4e1eaf72acdc7c1c6610178a11596ec，与本地编译片段一致；557—564章新 blob c4e48f3af0035fb882a33d58a597f9e9504b3966。测试入口进一步实际纳入完整前18章重建源及5个改动片段，取消第10章引用占位，以真实第10章标签验证；XeLaTeX退出0，共24页，中文字体嵌入及Unicode映射均通过，日志无缺字、过宽行、未定义引用、重复标签或TeX错误。此为前18章加局部片段，非全书或两组完整章节文件编译。全文仍待验收。


## 统一合稿阶段04（v0.119）：薄尺度与增长模数 Jacobi 和回填

基线 9b0c2855052f9dc2706dba4b8012579b01ec9c39。修改原第126章（3302f75149af9117a0d5030c1b3f541b682586ec）和第557—564章文件（b294c844e734f54e6b4faade3f99f5ce91cae527，仅第557章增补），不增章节、不改编号。第126章保留原积分及 PNT 接入论证，补齐有限导子一致 NoExc、主特征 Laurent 常数、统一尾积分和 thin 组装；第557章将 twistK 归约到三项真实解析输入。前件明确：PNTAPRelW、page_across（由 ZFRDirichlet 提升模数而得）、ExcBound 指数1。第557章候选集下界与唯一例外控制均为条件式，不能声称无条件数论供给已经闭合。

| 固定 Lean 源文件（7cbf7a0） | blob | 对应与边界 |
|---|---|---|
| MeanSquareBounds/twistK.lean | 07e569eaf54b3b91fedad4117991838a23b93603 | 557 增长模数、阈值及唯一例外；简化渐近阈值，正 U 范围 |
| JacobiCharacterSums/MSqCount.lean | 6883d25c4f9fcd1dbe49b19e4dea23bfe8c87935 | count_a 候选集计数，保留 PNT 与 ExcBound |
| JacobiCharacterSums/MSqOrth.lean | 95bd2dd0db29ec20c5d208ef22c8627dab591a4b | jacobi_separate、单位陪集 CRT 分离 |
| JacobiCharacterSums/MSqPage.lean | b209f60afe70e6c96a6c59dc90d67bf8f330bccd | page_across 直接调用经典无零区，作为显式输入 |
| JacobiCharacterSums/MSqTwistB.lean | b59dc9c511610ee5d4cc877702b18ef933e3a3c4 | twist_one 相对误差与剔除小素数 |
| JacobiCharacterSums/MSqTwistC.lean | 96109d8c74b74048f56c1549c9f1936f84292574 | liX 上下界及指数吸收 |
| MeanSquareBounds/SmallZeros.lean | 181f5dee248928e109c200108f64da26ec04d21a | 126 有限导子最小半径 |
| MeanSquareBounds/GIntegral.lean | 2aec6ab92f2444079d849f50b20ec83a37343728 | 126 以绝对可积和 Laurent 展开替代源分步识别 |
| MeanSquareBounds/Thin.lean | d322f531dc42b40bee2cddc76f83f53a2f592ba6 | 126 统一薄尺度结论，psi_thin 保留为前件 |

参数：L=log Y、u=log U、Z=mY^A、log(ms)≤log Z≤8u/L²；k_M≤Y^(-B)/16、r≤Y^(-B)/32、U^(-2/5)≤Y^(-B)/4；候选计数 π≥c_e U/(4u m²)≥U^(19/20)，去掉小素数后 ≥U^(9/10)。Jacobi 总误差≤9Y^(-B)|P|/16。接入 meanSqK 时 A=800K、B=K+1，常数6826不变。薄尺度指数 2ε/15、ε/6 均大于 ε/8；阈值先于导子和 y 选定。主特征积分常数为 -1-γ。文献实际在线核对 NIST DLMF §25.15(i)、25.15.9、25.15.2、25.2.4。所有新增结论均不把 GRH 当作前提；全传递依赖、公理和专家复核未完成。原 Lean 证明项未重放。

局部编译：thin 片段 71c6d06a90858cb030c6346af8f9a09ba85bf843、twist 片段 0eb1f2ada4061c39eeb5263be39fb9c0b84436af 已与本地实际编译片段 Git 哈希核对。相同 ctexbook 文档类和中文字体、两章编号测试入口，XeLaTeX/latexmk 退出0，共5页；日志无缺字、过宽行、未定义或重复引用；中文字体 emb/sub/uni=yes，文字提取和缩略渲染检查通过。PDF SHA256 560b2258e365e8a620a6f120ea39ec4eab0bd764ee9619b6bc58308ca563c740；日志 SHA256 6e75a1dea4e526144aea70c1f00a11a2499003186ca56e3159a8a94ea7217f14。仅测试两个新增片段，不是两章完整正文或全书。PDF/日志本轮对话交付，仓库保存验收证据与源码。原第126章首段积分公式在测试入口未重编，不能宣称全文已验证。

后续：把 PNTAPRelW、ZFRDirichlet、ExcBound 的既有章节逐项回链，继续 zero_density_box、box_of_S、psi_thin 的真实底层证明；第211章反例隔离、主稿整本编译、最终去重与专家复核仍未达标。


## 统一合稿阶段05（v0.120）：局部无零盒、轮廓差分与共同尾项

基线 4b8e0c58e962ba60aaab65024038570c90b6e724。替换第137章为同一尾项证明（blob 3fbbfe74d377116209b79e9dbe9f71411f512417），第560章新增矩形移线和有限差分，并保留原 kappa4 更精细对数导数证明；第559章引用实际 Box 组装（557—564 文件新 blob 92e420dbb6a9d1f27d9e88fb731dff5af12cd170）。不新增章节，不另建平行稿。历史第137章替代 Perron 参数路线保留于固定基线。第38章反演与留数、第43章局部展开、第557章 Chebyshev 和 Mertens 粗界统一复用。

| Lean 固定文件（7cbf7a0） | blob | 纸面位置及差异 |
|---|---|---|
| MeanSquareBounds/BoxOfS.lean | 2744746f957268e351b72b7e971600b943f9ebdb | 第137章命题，条件式三项组装与精确有限分裂 |
| MeanSquareBounds/TailKExp.lean | 674d74e662e64a2fe4a6a814a3e7698d31e15f3b | 第137章 tailK，统一阈值及三项误差 |
| MeanSquareBounds/kappaC.lean | 273e16eba8cc46996e2d49ef9b34f79b5b08354f | 第137章推论，利用已证明的粗界取绝对常数404 |
| JacobiCharacterSums/TailFinal.lean | 67d89c0b72c4a974e6618ebc119a712eaabd602b | 第137、560章，尾项及对数导数接口；不声称重放 box_tail_bound |
| JacobiCharacterSums/TailContour.lean | 172dc8ec7a49b85b8140055cf79571e9c2549d38 | 第560章矩形移线，纸面替代常数 |
| JacobiCharacterSums/TailBox.lean | b8b4f4cc6394bf41b98785ef73ca3103d27bad7f | 第560章以第43章局部展开替代原圆盘展开；仍显式依赖其输入 |
| JacobiCharacterSums/TailKernel.lean | 273baceebd903def0ae78b7e6da127dda564aaf1 | 第560章左边差核，实变量积分与距离下界 |
| JacobiCharacterSums/TailContourA.lean | ea59fc977659c635ee16f918db83384278e9f52b | 第560章留数、方向与符号，复用第38章 |
| JacobiCharacterSums/TailContourB.lean | 60e733fe001a26c04eb00fe0d927ed96fa7a70af | 第560章左右尾及横边估计 |
| JacobiCharacterSums/TailDiff.lean | 751433e12522a1fae4f02a8b2b136fe1d057fe79 | 第560章有限差分计数及逐项上界 |
| ZeroFreeRegionGl2PrimeChoiceResults.lean | 6425db0ab2f90e8ea80b3f479062dd0c2b5ad7f7 | 第137章 finite_splitting_of_group 代数恒等式，核对总定理中的调用 |

参数：0<δ≤1/800，σ=1−1/400+δ，T=Q/2，局部展开误差和零点计数的绝对常数 E,J 显式保留；B=3(E+J/δ)，Aδ=64B+384。统一窗口 x=Y^K、z=x^400、η=x^-2、δ=ε/(1600K)，实截断 z 不取整，有限和按 floor z。第一项≤AY^(3ε/4)，第二项≤AY^(404K)exp(−Y^(ε/6))，第三项≤802。阈值满足 Y^(ε/4)≥3A、第二项≤1/3、Y^ε≥2406、Y≥16。kappaC 取404log Y；kappa4 的4log Y 仅在另一个更强尺度与 0<ε<1/52 的原前提下使用，不能混同。有限分裂符号 G=−S−v tail，tail=−L'/L(1)−P_z。没有在 s=1 直接逐项求导。保留实际无零盒、统一有限和、扭曲本原化、局部展开的经典前件。第43章的 Hadamard 及 Gamma 文献定位仍待补验，未伪造外部书目。本轮没有独立专家复核、Lean 重放或全局无循环认证。

编译证据：实际第137章替换稿 blob 3fbbfe74d377116209b79e9dbe9f71411f512417 与第560章新增片段 blob d2953fdf02465b789ad7245462b341328754f93b 均和实际本地测试源码 Git 哈希一致。XeLaTeX/latexmk 退出0，共6页（2页引用占位、4页证明）；日志无缺字、超宽行、未定义或重复标签，中文字体嵌入及 Unicode 映射通过，文字提取及四页证明缩略渲染目视检查通过。测试 PDF SHA256 e5d8ad6a73e2aae5893c4bf7c59a250280850257c48b0614780c38bc526479c8，日志 SHA256 10d9f2b907463ce222446034bffa5aa64328a996c3885ac5d453b0757db213d6。引用占位只验证排版语法，实际标签已经在固定仓库第38、43章读取核对；不是全文编译。历史第560章 kappa4 段落未在该测试中全量重编。贡献为条件式纸面重构及参数统一，不声称新 GRH 证明。下一步 zero_density_box 的证明链及第43章局部展开上游精确定位；完整中文 PDF 与专家复核仍未达标。


## 统一合稿阶段06（v0.121）：零点盒计数独立证明与去重

基线 6cf9835d5648b049b045c29476a0d02101d93236。原第121章和第565—568章存在两套截断计数证明。保留原编号及原标签，以565—568章的四引理及定理 thm:zd-box-568 为唯一详细证明，121章改为计数接口。569—572章原文字节不变。新章文件 blob 1fc0f94e9d70ec1d18991e562861fbbbf3d1d097；121章 blob 3fe5a7ec145ba4e768e8190e7ef8ae20e682981f。第35、559章原有输入现可由该定理提供（实际扭曲本原性及其他筛选输入仍需分别检查）。不增加文件或章数。

| 固定源文件（7cbf7a0） | blob | 对应 |
|---|---|---|
| CountZDefs.lean | 3969c470a932b535ac5318bbd06ad59b39b6ce37 | 565—568 定义与量词 |
| CountZMoll.lean | 695887c563f93af1e9b005e4eb49336710efa378 | 565 mollifier_identity、coefficient_square_bound；除数界直接自证 |
| CountZDetect.lean | 2ffebebe6a5054dbdf724750e312d1199a497802 | 566 zero_detection；较紧的尾项 |
| CountZDual.lean | d48f134703bca4d6d18eae55220aef0077972906 | 567 duality_inequality |
| CountZPair.lean | b63ed7d2bf0182fc97e7224e2fc8d432b9c1d20b | 567 pair_sum_bound，CRT 与导子唯一性 |
| CountZTwist.lean | a4a026dcec6190158e35f297b9d92465f2c4b5cc | 567 pair_twist_bound，连续部分求和 |
| CountZBlock.lean | 35d9ee9d0b4bd41289b802707d9f32f139383ede | 568 blockCountOf_statement |
| CountZNum.lean | 5b0665a4e4ed2e6e6cbeb516a1061445c6d5d68a | 568 numeric_constants |
| CountZFinal.lean | 2ad2aed402df5c9d2d56f604aa7e763bd716966b | 568 final_bound_of_assembly |
| CountZAll.lean | 05913e317e80aa22414e39b3dbdb2be45507c2f9 | 568 zero_density_box |

关键差异：原 BlockCount 前件要求 Re ρ<1；纸面证明只需 Re ρ≤1，由 Euler 乘积得到。检测阈值 1/(2J)，X=ceil Q、Y=X^4、J=8(floor log2 X+1)、N=2^J；Y|P|≤2X^(-3/2)<1/2。系数平方和 C U^(-197/200)，C 为有限素数常数乘积的平方；不调用源 FX.divisor_weight_bound。交叉项 8Q^3、行和 U+8Q^3R；64C(32 log Q)^2 Q^(-47/50)≤1 与 (32 log Q)^3≤Q^(7/100) 为共同阈值；块上界 2^20 Q^12，终端指数 9/50+7/100=1/4。常数 C_b=max(ceil(Q0)^2,1+8C(2^20)^(3/200))。原 Lean 证明项未改动或重放。

文献实际核对 NIST DLMF 25.15.1、25.15(i)、25.15.2（2026-11-24），用于定义、解析识别与 Re s>1 无零；没有引用未经确认的定理。数学依赖仅为有限和、CRT、除数分解、部分求和、Euler 乘积与初等复分析；不使用 GRH、相对 PNT、Siegel 零点或几何供给。在传统数学证明层面，该特定盒计数已重构，不声称全部零点密度或全局 GRH 已证。原 Lean 传递公理尚未审计；专家复核未进行。

实际编译：第121章及完整565—568章联合 XeLaTeX/latexmk 退出0，共5页，所有新增引用真实解析，无缺字、超宽行、未定义或重复标签，中文字体嵌入及 Unicode 映射通过，缩略渲染目视检查通过。四章片段 blob fb9d88aebb94d0b8392cbf0592b50aa9fc7ff7ed 与121章 blob 均与本地测试一致。PDF SHA256 5de592d2efe5297ff0f531ad2ef065d696e0e1856730d07f8394faf4683778b8，日志 SHA256 f1663a9bcb67ccc7fec1353c24e41a10e89d9fadcf6e48a9b40bff2c32322d3f。非整本编译。贡献为纸面整理、移除不必要强前提与消除重复；无新 GRH 声明。下一轮优先 PNTAPRelW、ExcBound、ZFRDirichlet 的实际输入核查。


## 统一合稿阶段07（v0.122）：经典无零区与 Siegel 距离的文献闭合

基线 8771c1bce6f7dda5d4083be451b62b4239912124。新增第74、106章的精确文献转换及第557、559章实际回链，不增章、不另建附录。106_ZFR_zeta_assembly.tex b1eea7bb78c097278cba34c53a74f6e9d99e8bd5；74_ExcBoundOf_siegel_derivative.tex 8d721d321d7afa1e839cbfa14992114bcf14d7a2；557_564_analytic_bad_sets_selmer_landau_window.tex 776de68a51de61171a3ef847681583eb50312927。当前仅在传统数学证明层使用已发表经典定理，不声称自行重证这些经典定理或修改原 Lean。

| Lean 声明或源文件（固定7cbf7a0） | blob | 对应 |
|---|---|---|
| Statement.lean：InRegion、IsLZero、ZFRDirichlet | a090de92b0ef66f98ad1ef8fb3a65e3c8aa4cc25 | 106 thm:zfr-cited-106；闭区域、极点排除、非主实、单重及同模数唯一 |
| NoZeroComplex.lean | b8c132fbe9a43bd99443274dc757e14b3debdbde | zFRDirichlet 的六项直接输入；经典定理替代整条纸面重证 |
| ExceptionalZeroBounds/ZFRDirichletOf.lean | 013d1bfadfd8fab50d27e35434f8f54348401138 | 106 闭区域常数选择 |
| SiegelWalfiszAPOfSiegelLower.lean | 7f597a8d5c9c8f1969835cb63bd14a77e857a750 | excBound_of_siegelLower、excBound；74 thm:exc-cited-74 |
| MSqPage.lean | b209f60afe70e6c96a6c59dc90d67bf8f330bccd | 106 cor:page-across-106，c0=cZ/3 |
| twistK.lean | 07e569eaf54b3b91fedad4117991838a23b93603 | 557 三项输入中两项由上述定理供应，PNTAPRelW 尚待全链核验 |

文献核对：Montgomery–Vaughan, Multiplicative Number Theory I: Classical Theory, §11.2, Corollaries 11.8、11.10，Theorem 11.14、Corollary 11.15，在线可检索全文文字确认；PDF 页面截图请求返回502，故未声称完成原书版面逐页检查。McCurley, J. Number Theory 19 (1984), 7–32, DOI 10.1016/0022-314X(84)90089-1，公开摘要明确乘积无零区 R=9.645908801, M=max(q,q|t|,10) 及简单实零；正文未取得。Tao 254A Notes 2 (2014-12-09) Proposition 51、Theorem 53、Exercise 54、Theorem 62(ii) 已在线核对。经典引理仅在其确切范围内采用。闭区域 cZ=min(c_zeta,1/80,1/4)，log M≤4log(q(|t|+2))；共同模数 M1M2≤Z²，log(2M1M2)≤3log Z；Siegel 非本原归约 f|q，β≤0 单独处理，cα≤1 且一般非有效。第557章只需指数1，第74章记录指数1/2。零点盒计数已引用568章，不重复计数证明。

编译证据：两个新增片段 Git blob 8576d1ebe7820714882efb5db9ff1cb640b65131、5eb64de86072f86613516fe1be5470d8583cc7dc 与本地实际编译一致，XeLaTeX/latexmk 退出0，3页，新增内部引用解析；无 Missing character、Overfull、undefined、multiply-defined 或 TeX 错误。PDF SHA256 5a0f88d1d26fd7e086716724631a6806aa05a5895d3ad898b2bd0b1b71a8513c，日志 SHA256 b879e631ef9354a94a6d6abb2cbe13090d273441c6e29a9f1b4712ad69e797e8。仅两段局部测试，不是第74、106、557—559整章或全文编译；557新增引用与实际标签文本核对。贡献归属原经典文献作者及固定 Lean 原作者，本文仅重构转换和回链。未进行 Lean 内核重放、全局循环证明、独立专家复核。下一轮优先 PNTAPRelW 的相对误差及 Deuring–Heilbronn 推斥和对数密度链。


## 统一合稿阶段08（v0.123）：相对等差数列素数定理的文献闭合

基线 92fd8444a48286bb0de2a8ef9fa957aa76f8d6cd。第116章新增 thm:pnt-literature-116，第557章回链。116_PNTFinal_relative_assembly.tex 915103f01302bc8c838417e223edb1c0bb10b1db；557_564_analytic_bad_sets_selmer_landau_window.tex 44db0c6435dbb128ee038d7b1ba5aab8e8a0581b。不增章、不新增平行稿，保留历史远近范围组装作 Lean 对应说明，不把其未核验叶节点称作已完成。

| Lean 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| MeanSquareHypWIff.lean | 0d25e5e062a1478f85f0115d7684eb9a6ff90f29 | liX、piAP、IsExcPair、mainAP、PNTAPRelW 的完整量词及空选项条件；116 |
| PNTFinal.lean | 616aec99297d346eb1570dc53468c5e9bf79886c | pnt_progressions_relative_weak_holds 的独立文献替代，不是原 proof term 重放 |
| twistK.lean | 07e569eaf54b3b91fedad4117991838a23b93603 | 557 三项解析前提已有纸面供应，实际均方与辅助素数对的接口尚待整体审计 |

文献：Jesse Thorner、Asif Zaman，Refinements to the prime number theorem for arithmetic progressions，Mathematische Zeitschrift (2024)，DOI 10.1007/s00209-023-03414-3；arXiv:2108.10878v2 原文第1页例外区域、第3页 Corollary 1.4、Remark 1.5 已实际在线阅读并核对页面图像。定理2.1 提供更强密度估计，但本轮不声称重证原 Deuring–Heilbronn 或 LogDensityM 叶定理。阈值 u=log X≥100 log M、s=sqrt X≥M^50，保证 s≥M^12；H(X)/u≤6F(X)，F(X)/φ(M)≥c_e X/(2M²u)，部分求和误差≤24rF(X)/φ(M)，低端相对误差≤10c_e^-1 exp(-u/4)。当文献无例外而源资格非空时，先固定宽域例外，δ>1/(26 log M)，Li 比率≤16exp(-u/(26 log M))≤1/2；误差重新相对新主项，不遗漏 none→无合格零对。c3≤min(d,d²,1/26,1/16)，阈值与常数先于 M、X、b 选择。此为无条件已发表定理加纸面转换，未使用 GRH；常数允许非有效。

编译：新增片段 blob fdaed31b0e51fcae093cac045d2ca11cda0a080d 与实际本地编译源一致；联合第74章实际已编译文献片段，XeLaTeX/latexmk 退出0，共3页，无 Missing character、Overfull、undefined、multiply defined 或 TeX 错误，中文字体 emb/sub/uni=yes。PDF SHA256 f3be94d968805fa7648a5a6cd219785addfa8e41a708fda815fd30f9998a999a；日志 SHA256 b61b892120830cadec9c5ed78aaa543dd635866ac5b8fde53898f9a299f6fc6e。局部测试不是全书编译。学术贡献归于原文作者及固定 Lean 原作者；本稿贡献为量词、相对误差和资格域转换。Lean 传递公理、真实算术几何、全书编译及独立专家复核未完成。


## 统一合稿阶段09（v0.124）：任意固定模数的完整两阶段辅助素数对

基线 81a3296492415bd3e23f566674b2790d55da3f60。替换第138章，blob b1bb0c5a87f20592b9a82b55a7906cf58630def5，原编号及标签不变。把原六扭转特例扩展至任意固定模数全体字符、三个非平凡扭曲、任意本原诱导者、整个固定幂窗口。第125、549—550章历史说明暂保留，后续去重时以138章为详细证明。不增加章或文件。

| 固定 Lean 源（7cbf7a0） | blob | 对应 |
|---|---|---|
| PrimeSetTwoBounds.lean | 45616f33334b6ef360b18a8e64c0eb325f9463b8 | admitted、Ind、GoodC、Box、BoxAll、GoodQ、GoodD、Rows |
| StagePow.lean | 2f7159075ea0e309f4a7ff7e237ede7b71bbe5e7 | 138 prop:stage-uniform-138，统一坏集比例 |
| Stage1Succ.lean | 79f79fe71e41f403a4d22e5b86540410748ac7c3 | 第一阶段及本原来源 |
| CharOf.lean | 3eeed8077330efa249cde313d99d89a7c09d8ba6 | 第二阶段，两种基础扭曲及 e'=6ε/5 |
| LogOddM.lean | 939d67273709b6304685578c54db13ee49c98296 | 初等素数积及 log m≤4z |
| TwistPrim.lean | 5443adc0075731900672030d140d5d8c85b668f7 | 互素本原扭转及非主性 |
| IndUnique.lean | d0784c03bdc5ca1b96fdd39a5a9fbb846a63cc0e | 任意非零模数单位上的诱导唯一性 |
| RowsOfMem.lean | f9d738eb0e0dce29b14633183dcafe3e0db5cb0d | Rows 全部同余与尺度 |
| PairShare.lean | 712579c16be75074705a2c5c00f69e2f5d835cf9 | 好集合及占比 |
| PairExists.lean | 7e63fdeda04264253733059bf951a4c1635cebaa | η=1/2 顺序选择 |
| pairEx.lean | 0020840fcf9b97e9e6e834c591e8516b9875e003 | 138 thm:pair-ex-138，任意模M的全体字符及所有诱导者 |
| CharacterBoxes/PairGood.lean | 68d04b506355e999c0f6020ee066c4967c1e6939 | PairGood/PairEx 的实际全称量词 |

常数与尺度：6826、404 保留；坏盒比例 C_b U^(-21/40)，有限和坏比例 32·6826 Y^(-τ)/(τ(1−2^-τ))；第一阶段 N0, U=exp z, m=8, a=3；第二阶段 F=N0 exp z、U=exp z'、m=16 q primorial_odd(z)、e'=6ε/5、z h²≤z'≤K² z h²，K²≤Y^(ε/25)，log m≤4z。两阶段均保持 τ，不把尺度指数与窗口误差指数混同。PairEx 取 N0=8M、τ=ε/2、K=A、z'=zh²；Q_j=8M exp(z+jz')，log Q_j≤3zh²；由560章 kappa4 得4 log y，而非从404直接缩小。无零盒与加权和均对同一素数对和全部本原诱导者成立。

当前纸面前件：第43章经典局部零点展开及单位窗计数尚待精确文献闭合。第557章相对素数定理、例外距离、跨模数唯一性与568章计数已具纸面来源。其余有限集合、CRT、导子唯一性和尺度核验已展开。没有使用待证GRH，未作全局传递公理认证、原Lean内核重放或专家复核。局部编译实际第138章替换源与第137章及第560章轮廓片段联合测试，XeLaTeX/latexmk退出0，共9页（2页引用占位，4页历史尾项，3页新138章）；日志无缺字、超宽行、未定义或重复标签，中文字体嵌入、Unicode映射及文字提取通过。第138章实际编译源码与Git blob一致。PDF SHA256 cef174fa06f6dc45a7e51c5fd98c52fba3cb45c1e84ab4a692010de214ffe9b4，日志 SHA256 25f601e42464680c304bf1670c0bd092669805edb59279ac92a38d8383bd6008。不是整本编译，引用占位不是上游证明。下一步核对43章精确文献及本章上游回链，然后进入 VWin、fieldChi、几何与 Theta 主链。贡献仅为中文数学重构与参数统一。


## 统一合稿阶段10（v0.125）：局部对数导数文献闭合及辅助素数对回链

基线 466db793388a8a8eb9096f351746fe4a8ee21b6e。替换43章，保留原章号及全部既有标签（含 eq:local-log-der-classical、eq:local-zeros-classical）；blob abea0648722a716be2861f39427fb7cde3366e68。138章结尾回链，blob eec00f63673709bbb49b3079f00827a673fcf2ab。不新增章节或平行文稿。纠正原43章 Euler 因子常数2仅在 Re s≥19/20 证明、却用于 Re s≥1/2 的不一致；全带3 log m，窄带2 log m。对非主 s=1 明确不出现主极点项。以经典 Hadamard 实部恒等式及 Gamma 估计，在 s0=2+it 取得非负核 ≤C H_m(t)，单位窗计数 J=5C；远项按整数层、两侧单位窗求和，4J Σ(H_m(t)+log(k+2))/k²，收敛且统一。右侧界用557章 ψ≤3u，故 D(2+it)≤6。全程不使用 GRH 或相对 PNT。主特征单列 zeta 极点；非本原有限 Euler 因子不改变正实部零点重数。

文献：Davenport, Multiplicative Number Theory, 3rd ed., Springer 2000, Chapter 12 equations (8), (17)，经 Habiba Kadiri, Zero-free regions close to the real axis, BIRS summer school 2023, §2.2 equations (1)—(6) 的公开讲义文本核对；原书未直接读取，讲义 PDF 截图请求返回403，未声称图像复核。NIST DLMF 5.11.2 和 §5.11(ii) 在线核对。此为经典数学公式的引用及独立局部化，不是原 Lean proof term 验证。137、560的尾项前件现可由43章供应，138章 PairEx 的经典局部解析前件回链完成。原 Lean 对应沿用 v0.120 和 v0.124；本轮没有新增读取或重放 Lean 源文件，未作新的形式认证。仍需独立专家复核全部依赖及真实算术几何主链。

编译：43章完整替换源码 blob 与实际测试一致；与137、138章及560轮廓片段联合 XeLaTeX/latexmk 退出0，共11页，43与560交叉引用实际解析，内部引用通过；第38章为测试引用占位，不能作为该章已编译证据。138章末段回链为编译之后的文字修改，标签 prop:classical-local-logder 与真实43章一致，未编译最终138修改版。日志无缺字、超宽行、未定义或重复标签；CJK 字体嵌入及 Unicode 映射通过（Noto Serif CJK JP 字体，非已确认 SC 版本）。第43章公式页已渲染目视检查。PDF SHA256 b084b16c48c40d5268bd05c557ac8b03b7b71de57066c024dbe654c4834297ee，日志 SHA256 c3c397b4456c0e7772c1e966ea8348344bb455544f057a260e14e0fbe67c898b。不是整书编译。下一轮以 VWin、WinPairs、fieldChi 为主，追踪 Green 和几何供给的真实依赖，不新增冗余正文。


## 统一合稿阶段11（v0.126）：窗口非真空性、圆分固定域与有限群阶

基线 0968a63952f91cd5ceb1f55f464169435aff1c72。在551及553章追加有限群及窗口证明，保持549—556章文件其他文字与708章编号不变。合并文件 blob b133caccb8698a10d584694d6c0161e2cb2ae7ad。新增片段 blob 8ea52cdacb22f952beef99e4324851bc6b099e9a、9864e65375e54762e9071a6855c1566077f49d24，均与实际本地编译源码一致。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| ExistsPageN.lean | 398eb8ed3528aa2666e9d3b2b09a582ad4390dd7 | 551 显式 PageN 与 VVle 单调性 |
| WinPairs.lean | 4670fec488d1eb59a3cc52dffc8d0eab16e16b0b | 551 J≥2 必要条件、401→400尺度 |
| OrdAny.lean | d83838c691b46df790ddad8daf5eb3e3ef5bb35a | 553 CRT 阶稳定，循环特例 |
| KerChiAny.lean | 7efe5b5ee486de194c58d52d6ee2cca720f5d7d2 | 553 导子整除及相等 |
| TwistAny.lean | 63ec76bee380a02bcd8a57e2c258919dd406f22b | 553 共用导子与有限字符机制，结构前件仍待审核 |
| IsChiField.lean | 181ab535373fb54af925bfdca6af685f6955ddc5 | 553 固定域识别，显式非真空模型 |
| FieldChi.lean | f3e2032b133ff64406a87e27438cdf467aa05a1f | 553 上游结构责任隔离 |
| TwistForm.lean | 5e8b1a992a393336dffd3603524526dfccfa1981 | WinDatum、KerChi、TwistForm 精确接口 |
| VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 | 551 Row0b→VWin 的直接调用 |
| TopMainZj.lean | 23b7a05606074da30e6f8eb3b3821e877a968d3e | 551 四组文献输入 |
| WindowBoundOfLiteratureLevel.lean | 01c499108485b16d33791a9e46fbb1e2af865522 | 551 lemmaK、ends0、I/II/III/V计数及 HV.Core.of_four_alt |

数学贡献：PageN 取 ceil((2+8ε)log x/log2)；VWinAt 与 PairEx 蕴含 J≥2，不能从素数对推出 VAt。对本原 ψ 的 EvenGrp.good_QS 前件，用广义CRT及本原性得 QS=lcm(2^(e+2),M)，循环族的阶 c2^e 在 e+2≥v2(M) 稳定，c=|ψ(S)|。实际 frame.ord 与像群的识别仍使用 ModData.ord_eq。固定域 E=Q(ζ_N)^D，N=lcm(2^(e+2),M)qd，次数 4c2^e；实际 HostRaw 识别以 KerChi 和 art_spec 为前件。TwistForm 仅闭合字符下降后的有限循环群和符号因子，不宣称验证 toA、xiA、A0 或 HostAx 构造。

局部 XeLaTeX/latexmk 编译退出0，共3页，日志未见缺字、超宽行、未定义或重复标签；CJK 字体嵌入及 Unicode 映射通过（Noto CJK JP，非已确认SC）。PDF SHA256 19d2a6cebc927bbad25bd630afc00777c201feea33cbbcbba44cf2924935f070，日志 SHA256 fe3f6da7e09de5b3afb2aeff516c1567b629b527a64d358851af670bf4d62467。只测试两个新增片段，不是合并整章或全书编译。未重放 Lean 或独立专家审核。VWin 深层证明未闭合，下一轮沿 HV.Core.of_four_alt 检查计数接口，尤其 count_i、count_v 的真实文献前件和量词，避免因已有 PairEx 误称 GRH 闭合。


## 统一合稿阶段12（v0.127）：计数内外分支与正规化总量

基线 ab2695f21cd2375253aed66162d0595624a59556。完整替换540章，保持原章号及标签 ch:vwin-count-assembly-540；533—539章原文不变。合并文件 blob 783bf1b1445bdfb225d23b206a3b8459d417f44e，完整540章 blob 21eb27fad3de7ee8c42844a4d0c9fa97ff73c570 与本地编译源码一致。不增章节或文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| Counts.lean | 0d9f87aacf2d53abe43d894c1d822f071599ee57 | 540 CountShape、CountI、II、III、V、Vs、Z 精确权重及分类 |
| SumBack.lean | a7171f896bbf50f4260bf9b8da6f912c2e08f33d | lem:hv-sumback-540，正分歧指数与先有限后正规化 |
| SumOut.lean | 781726edc101d9f7bfae6b49bf68a1d1f1f67ee5 | 外部素数 C1+3K+4 |
| LayerLe.lean | 88eec332233203a9222b50ad7e77772490b3cce0 | CountIV、PlusLe、SumIn、SumOut、PointHV |
| FinalLe.lean | a5962f0dfe251e6b4db935e87d7c15aacf279d2e | lem:hv-inside-540，sum_split、final_le、sumIn |
| RedAll.lean | 6103fbe7aa2f79611d9507d812e14dba62aa0a07 | 降系数逐层损失前件 |
| RedPrime.lean | 9b5f1ab583d11365a37d6db8b573168f825ecbe7 | 不整除指数的零损失前件 |
| PointArith.lean | 494089e0cce2cf2e342ae05b6e2a69d52413f7aa | 固定坏处常数拼合 |
| CountZ.lean | 5601df23547fac2586abcd3717f6ae7c468e8b03 | PropZ→CountZ，未独立重证 PropZ |
| ThmHV.lean | e5d8b97420078b2d97086d847f6db8e2c8953e63 | PointHV→ThmHV 的主机条件 |
| JointWinOfCounts.lean | 2f86e49421d870aa158af11ad1388da80b5d70d1 | pointHV、thmHV、jointWin、vwin 组合 |
| HVCore.lean | f4b900eb48df14f16eea03d08b7d9ef077f3d4a1 | of_four_alt 其余真实前件 |
| LinkedUnlE.lean | 01ff1f8cd56f56488e044a35443a8eda3d5d0e3e | CountI 与 CountV 实际调用 |
| CountVOf.lean | c875ff7cfd31de0e8df8d3a528b956f83b20dd57 | CountV 的 abstract_count、vlen_le、HostNumber、finiteness/duality/euler 前件 |
| KatoTwoWOfPublishedH.lean | 173e543c2fd302a44a7ab1aca9b9d4167d0097c4 | CountI 的 Kato 接口，保留局部与基变换前件 |

数学改动：以 W=Nt，VLe 已含 log l，外部指数 C1+3K+4。内部素数 l∈Bchi 固定，q0=chi.N（非辅助 q1），奇阶字符跨层并集大小≤q0，每字符全层预算 B+W^C4；其余逐项加权≤W^(2K)，K=max(C2,C5,C6)。降系数损失每层≤W^6，偶奇字符并集≤N，乘权后≤W^8。精确统一 C=C4+2K+9+lq0；合计有限坏处 A=C0+D+k0+k0D，D=ΣC_l。明确 CountV/CountVs 的互补分支。所有长度先排除 ∞ 后再正规化。上述为有限和、常数及逻辑量词的条件式证明，不宣称四类算术计数或其上游已证。HV.Core.of_four_alt 另有 Poitou–Tate、局部有限性与对偶、LemmaK、Ferrero–Washington、PropZ、ThmBcFree，内部还需 CountIV、Vs。后续优先核对 KatoTwoW、CountI 的刚性/同核轨道输入以及 redAll/降系数证明；未作 Lean 重放、全局公理审计或专家复核。

编译：完整540章 XeLaTeX/latexmk 退出0，3页，内部引用真实解析；未见缺字、超宽行、未定义引用或重复标签。字体已嵌入、Unicode 映射通过；指定 Noto Serif CJK SC 家族但 PDF 内部 PostScript 名显示 JP，且斜体/倾斜字体有替代警告，不声称已解决全书简体字体。第二页已渲染目视检查。PDF SHA256 427de3ffab888980fea5f91cd1ec5d2021434a70296a391a54e23ec2a50d03cd；日志 SHA256 aa18a8003267f9048231fd7559543ef1d84ba6890e68febe413511de836265bb。只测试540章，不是全书编译。贡献仅为数学重构和审计，不声称证明 GRH。


## 统一合稿阶段13（v0.128）：CountI 同核轨道及双素数赋值预算

基线 b05b3a72178cd62391f1039a6214e44eb8f32c4a。追加第542章证明（不增章），541—548章合并文件 blob ce8e834963c48b9d404ddc25f38caf8fe23c2f1d。新增片段 blob 7eb414eb9aad16fb589e4a187a02aad1d1efe8cb 与本地编译一致。

| 固定源（7cbf7a0） | blob | 核验内容 |
|---|---|---|
| FPropGKU.lean | 4887bdf435a54a8ab856102e15d60da39d041970 | orb_equiv、vl_bound、PropGK 的组合 |
| FOneCharU.lean | 3560d196d696e5ebceded72e747a060392837b91 | oneChar_unramU、coefIndep、model_upper、vlen_le 及刚性前提 |
| KatoTwoW.lean | 3d30a9b6d531fa4091c0b1fc60922672889b9c33 | Used、新形式附着及 WitAQ 的双 Selmer 消失声明 |
| KatoUse.lean | f4c048cb3bf45f91461b536bae82636a22467ed3 | PropGK、CorGK 的真实量词 |
| CorGSumLog.lean | 39005a0a8594b8cd96d19794ee58dd04cdd35f52 | 双辅助素数及整数对数预算 |

两条引理分别证明非空同核轨道沿系数嵌入双射（用固定见证的整数幂），以及正范数乘积不等式取负对数的方向。PropGK 的整数 D_p 必须先于剩余特征 l、闭包、系数环及表示族选定。双素数命题按 l=p 与 l≠p 分组，分别使用 D_{p'}、D_p，不需两整数互素；常数2与源 CorGK 一致。不把整数赋值预算当作 NumberU3U 的非零证书供给。KatoTwoW 仅覆盖 Used、附着及 WitAQ 的双支结论；其自身、刚性、NumberU3U 非消失、coefIndep、Frobenius 迹目标识别仍待独立核验。非空轨道见证不可删除。redAll 上游尚未在本轮展开。

局部 XeLaTeX/latexmk 退出0，2页；新增内部引用实际解析，无缺字、超宽行或重复标签；字体斜体替代警告仍在。第一页渲染目视检查。PDF SHA256 b15805e8c31952a8c4c6fbc838a3ecf2ef70c0dac068446493bc07d38cc30601，日志 SHA256 e274bc5a2b2ebcafd1b1692760fa29e8300c74ce8a2ad5445fe4a02f7badb4c1。仅测试新增片段，不是全章、全书或 Lean 编译。下一轮优先追踪 NumberU3U 的整族 Frobenius 非消失证书，及 KatoTwoW 的 twoS、WitAQ、LocQ 真实前件；不得用本节组合冒充深层证明。未完成 GRH 独立验证。


## 统一合稿阶段14（v0.129）：统一 Frobenius 迹证书与 Kato 前提隔离

基线 646a9f2f109017a04b792b842d249865c9eb9ea8。在542章末追加两节，541—548章合并文件 blob 3d4a8f1d424de1f7dd49954bd1b9af6e1d2c576d，新增片段 blob 9206f498a1fde1a46858bffbb00bc39328cec6a7 与本地编译源码一致。其余章节不变，不新增章或文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| NumberU3US.lean | b31b9a1b9f3e84a792e915f864c681034c9eb258 | NumberU3U_s 的全部量词、Adm3U_s、OneCharU_s |
| KeepNumU.lean | a6575d1cde8b7fa3d393f739d9b9f0e3e7b22ba7 | 两类迹数据拼合、常数及未闭合前件 |
| Classifies.lean | 6a79b362efaef184a302c96e631e34613abd8f49 | TrData、Classifies、带标签不交并 |
| EisensteinTraceDifferenceLogBound.lean | 8a55cbfdf728181e437f826fca2927d454bcc096 | 迹差非零、整性及对数界 |
| FrobeniusTraceNormNonzeroLogBound.lean | f668c92985c3f460cc8d179e2da941b24d19dfa4 | prop:trace-certificate-542 |
| ExistsIntEqProdOfGaloisPermutedIntegral.lean | ffb9d33215ac16f9f4b466db71f61e76a8c3af5e | 有限正规扩张固定域与整性 |
| AdicNormProdLeProdOfInjectiveClasses.lean | e47d9f0941ea6c660ae72a937b15c6d0c5ded1c0 | 单射子乘积不等式 |
| EHostNumberU.lean | f57281a04437bd5c364ff52e68efa331d27283da | NumberU3U 为 HostNumber 的真实输入，未重证主机接口 |
| SphAtTw.lean | 6d17b39eca35cd05618e8a7d52d9997a3bbee738 | twoS、圆分扭曲运输及 VanishOrdL 来源 |

数学结论：令 a=q^e≥7，F=a t-z-a-a²z⁻¹，0<a²−4a−1≤|F|≤2a²，且 F 整。两族指标在复域自同构下置换，有限正规扩张固定域给全乘积 D 为有理代数整数，非零；log|D|≤|O||S|(2e log q+1)。l∤q 时 |a|_l=1，每个代数整数的 l 进范数≤1，分类单射保证保留因子不重复。D 先于剩余素数与表示族构造。两类计数输入的参数 c=5(c1+c2 dK^A2)，A=A1+A2+1；虚二次域 q=p^f、f≤2。此证明不提供实际 TrData 的存在性、所有共轭的归一化迹界或分类完备性。KatoTwoW 的 WitAQ 不直接等同 SphAt，twoS 经 LitCoh、SrcS、Final.zetaUr 及 VanishOrdL；仅证明有限圆分扭曲条件的稳定，不声称 Selmer 消失已独立证明。后续优先追踪 zetaUr、SrcS 以及 CM/有理域本征系统计数的真实上游。无 GRH 调用于本轮代数证明，未进行全局循环及 Lean 内核验证。

局部编译：新增两节实际 XeLaTeX/latexmk 退出0，共2页，内部引用解析，无超宽行、缺字、未定义引用或重复标签；CJK 字体斜体替代警告仍存在，PDF 字体嵌入及 Unicode 映射通过（PostScript 名 JP）。第一页已渲染目视检查。PDF SHA256 56a3d8ed954057f59094372d83f98aa20d0c4166d22c4ee90b04bb362af72790；日志 SHA256 c0a0025ef60fef5f0764f6ec26f80b02e0be499ac10bc6bbdf1cc9acd8ecb1c5。非整章、全书或 Lean 编译，独立专家复核未进行。贡献为纸面重构及依赖隔离，GRH 整体未独立验证。


## 统一合稿阶段15（v0.130）：Euler 系统局部特化与消失链

基线 aec63e5c268a2f7f99b825196cd53d19aa2bd8b4。542章末增加一节，不增章；541—548章合并文件 blob a5af4289bf023b840174adf1fa3602842f9832b2，新增片段 blob e609873eeb5b0ab39e81a17013bc33c96b838378 与实际本地编译一致。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| UnramifiedZeta/ZetaUr.lean | 966eeb6b3e84db0816031f7dba15abf9a7bfa3ff | Final.zetaUr 两半组装 |
| ZetaElementsUnramifiedOrdinaryOfEulerSystemInert.lean | f1a5c60b0be16f277024457eaca635d6dd5e38e8 | 同一数据 Sys/IwSys2/SpLink/Pin 与 NzAt |
| Statements/CuspidalUnitaryTwists/ZetaUr.lean | 034545bdfa05ae8d6ecdc703648b25c43b5feb7b | SrcUr、Nf 量词 |
| KatoGlobalUnitLawOfSmoothedClasses.lean | fbbb2fb7bde7a280bfff9ac0f4755b7dc1f76c01 | glue2 的整性、平滑律及投影前件 |
| ExistsAdmissibleHeckeProjectionNonvanishingStatement.lean | 9efa5c1f5148855c0d648d0459537c44d886806c | 真实 Hecke 投影前提，未重证 |
| IwSys2.lean | 05a0a336e3bf3158873b13278ac419b90f22943f | 层余循环律与分布相容 |
| NormFactorLeOne.lean | d8c0baba53cac13e0a989a782ea0a261023603b4 | conj_law、范数、pLocu 同层反证 |
| NonvanishingTransferCharacterSumsPowerSeries.lean | f6be33094df35a5d18ec1140352d731cea1dd777 | smoothing_factor_ne_zero、Mellin 与 Gauss 和比较前件 |
| NonvanishingTransferCharacterSumsPowerSeriesStatement.lean | e8789c0d6db0df4e43a048e45c1ddc6c8195a652 | 非消失传递的准确量词 |
| QuotientCharTrivialInertiaCyclotomicTowerStatement.lean | d3bd42fabbd409950b04eeee9405c38d89d1dc66 | 圆分核的商字符平凡性前件 |
| VanishOrdL.lean | 764ddfc0ef1d88ca9f4daf6f34b28ad227818a1b | SrcL、admitted 范围 |
| VanishOrdLOfZetaUr.lean | f96106ac13c4c557e72047f0873a5cecadbe7ca2 | 普通正规形及同构运输 |
| LocPublishedOfLitCoh.lean | 9203c222899ef4c46213ecfebafb4a172fb52794 | es_vanish 的四项转换 |

独立重构局部余循环共轭律及平滑因子非零和范数界；非零不蕴含单位（l=3,c0=4,e=1，u=-15）。有限层圆分核不可反推全塔核。超度量误差取最小精度。pLocu 在明确前件下，以 r=max(r2,r3) 同一层、同一本原根的严格下界与非严格上界反证，保留每个精度的层阈值，不把 SpZero 误作逐层恒零。真正未闭合：pCore、Pin7 比较及非消失来源、Mellin 识别、全局 Euler 系统及平滑类整性、Hecke 投影供给、严格 Selmer 消失和局部条件运输。未声称 KatoTwoW 已独立证明。无 GRH 调用于两条代数引理，未完成全局循环及公理审计。

局部 XeLaTeX/latexmk 退出0，2页；新增内部引用实际解析，无缺字、超宽行、未定义引用或重复标签；CJK 斜体替代警告仍在，字体嵌入及 Unicode 映射通过（PostScript JP）。第一页渲染目视检查。PDF SHA256 0282731a53ac37a68add86b2bb09005c7e46b18bbf3c59287a4ee4520ad6a7e2，日志 SHA256 353c82faf23930620e24392fb40fba23a5d6edb9a7c26ba79476818ce84fec36。非整章、全书或 Lean 编译。下一轮优先追踪 Pin7 的 hNZ 真实供给及幂级数识别，避免将比较定理的前件误标为证明。GRH 尚未独立验证。


## 统一合稿阶段16（v0.131）：Pin7 非消失矩与幂级数识别

基线 099f2521438dce46724788572522e543b19bb44d。542章末补入一节，541—548章合并文件 blob 2be8803724074352e59be095f0e90712299e3d66；新增片段 blob 11f5a401752f3bda2035a3c37217582843ab7a54 与局部编译源码一致。不增章或文件。

| 固定源（7cbf7a0） | blob | 核验 |
|---|---|---|
| HTPresNuOfPolys.lean | 6134ea64de93752c3601937abda5a42ac94bf355 | Pin7 的最后非消失量词 |
| RhoFrob.lean | 908928623244c1b03da0dd2f3890b449fef7bf2c | Meas3、PinOf、SmNz |
| DistributionApply.lean | 7777db92f2aee50cca81ab1e597d8395dbd7953f | meas3、riem0、final 的非零矩 |
| LawMono.lean | 16d0d6d90cb82eeeae63604ecdcb1f7987d55ddf | pinOf 直接传递 meas3 的 L,n0,r1 |
| SmNzNorm.lean | 6a768255aef417c10d6082af511a28ce09824d7c | 四项矩分解 |
| AdmissibleHeckeAlgebraOfGenerated.lean | 5d11bd380ad23672fa6e3553a2dfa4e5470472c7 | glue2 八项平滑矩与 hPin |
| CoefficientCongruenceOfTwistedValues.lean | 2c71cf21cb3dc76ebf83a954eec83b40e107ae92 | 离散赋值最大系数识别 |
| SeriesEqZeroOfValsTendstoZero.lean | d7a89f39912bd137c2a92d5eea62b7ca4968ac1e | 任意精度推出零级数 |
| PowerSeriesEqOfCongruentValuesAtPrimitiveRoots.lean | f5997062dda99ade809cb022524ed34446e4270b | autoPin_congr，复合幂级数与最低项比较 |

纸面新增：lem:pin-moment-542 用超度量不等式直接得 |S_r|=l^(-r)|A|，共同阈值不依赖本原根；A=κ ι⁻¹(v) Σ β_i φ(t_i)t_i^e，非零由源显式见证。四项矩分解、八项附加因子 1-(l+1)^(e+1)，均保留真实自守供给前件。Pin7 的 hNZ 实际从 meas3 经 LawMono.pinOf 传入，meas3 还需分布有界性、有限系数域、Amice 插值、riem0 与限制单位和的比较；未重证这些输入及 chapterM_holds 的 v≠0。lem:pin-coef-542 利用有限扩张的离散赋值和最大范数系数的最小下标，严格区分根处边界识别与内部聚点恒等定理；prop:pin-auto-542 通过完备化中收敛及截断尾界，F=A(B∘P)-u(A∘P)B，P=(1+T)^l−1，比较最低非零系数得 u=1；对固定 m 使用 K(w_m) 而不要求全部 w_m 落入同一有限扩张，恢复每个 k、m≥k、所有 n 的系数同余。独立代数/局部解析部分不使用 GRH。下一轮优先追踪 ordinaryEisensteinEigenfunctional_exists 的 chapterM_holds、MeasMu 的非零矩见证及相应插值定理，而非重复 autoPin 组合。ZetaUr、KatoTwoW、GRH 整体仍未独立闭合。

实际局部 XeLaTeX/latexmk 编译成功，2页，新增引用解析，无缺字、超宽行、未定义引用或重复标签；CJK 字体嵌入及 Unicode 映射通过（PostScript JP），斜体替代警告仍在；第一页已渲染检查。PDF SHA256 af266c0f4ae2c68f04227f643e286b7a2e74bc31ccac7c7bca52ec658ebf0fde，日志 SHA256 1b026a2cb131f39d35cabcafc3219c93eac84761542ef3f88893813f6da92569。仅测试新增片段，非整章、全书、Lean 内核或独立专家验收。贡献为纸面重构与依赖审计。


## 统一合稿阶段17（v0.132）：边界非消失与普通根、平滑选择

基线 11c1d1c7a0d224519a8069ef375e92fcbb695015。542章新增一节，541—548章合并文件 blob f9d83b8704d3dd5f352c2d378697b73e51de6b1f，新增片段 blob 1278e6c2b6edb06abcc15b0c3fdb4742676e423d 与实际编译一致。不增章或文件。

| 固定源（7cbf7a0） | blob | 核验 |
|---|---|---|
| OrdinaryEisensteinEigenfunctionalExists.lean | 88f9e2320ce505a18e9c769f26c96c59fddac62c | chapterM_of_level、chapterM_holds |
| TwistedLvalueNeZeroEdgeStatement.lean | 961fe76b3d9a5e8ce7572ea3d8610347cb3dfd74 | 非消失范围 w≥(k+1)/2 |
| TwistedLvalueNeZeroEdge.lean | 5b31a35e4890ce8549c7cbad6cf234749f90f9d3 | 归一化、Hecke及Rankin输入 |
| GlobalPositivityIneqMultiplicativeCoeffStatement.lean | 61276a380f014915f2f52a649688d0c8db4b15ba | 有限好素数集正性不等式 |
| GlobalPositivityIneqMultiplicativeCoeff.lean | c5888304eca5745f93ef01aa321f3c14ad8c76c2 | Euler乘积组装 |
| LseriesNeZeroReGeOneOfPositivity.lean | 91b57b516f2bab902d21c2e79b7b6020ebb9573c | 边界反证 |
| UnitRootSplit.lean | ea99fce5e21d31925b72c0b9ea13fa372ea41d16 | 普通根选择 |
| ExistsCharParityMulNeOneMulInvNeOne.lean | 2bc6e2c4b30d94680ad87fba4100cce8237033eb | 同奇偶三候选 |
| SmoothingIntegersTwoCharacters.lean | fc52dabdfd0f347a33d9864b3e06c4643aea0c1c | 双字符平滑整数选择 |
| DepletedNewformPrim.lean | 187e64945301a578024f9d326bce36238424371c | 扩层及耗尽Prim接口 |
| ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean | f7342745bc233f2c625dc2db3a214e578d780f45 | Rankin展开、坏处因子前件 |
| MuModelProductValueNeZeroOfDepletedStatement.lean | 870d770ff78401acefff5231447fa7713e3dafb5 | Atkin–Lehner后非消失运输接口 |
| ExistsMuModelMeasureOfEigenfunctional.lean | 279fdccf36f98fb97ca108cd7079a53d3554d43f | measMu_of_eig，分布四项属性 |

数学贡献：prop:eis-positive-542 从系数增长得局部根≤sqrt p；以乘法递推的平方和有理式及实对数展开恢复精确常数2(1+1/s)，不额外假设Ramanujan界。cor:eis-edge-542 保留Rankin均方及延拓前件，固定有限素数集后取s→0，不交换无穷和；模8M的-1类由116章固定模素数定理推得倒数和发散。lem:eis-choice-542 用模r偶字符三候选及两个真核之并，CRT选择整数d（源不要求素性），e=1和e>1分别处理；普通根由超度量三角不等式。chapterM_holds 实际扩层、耗尽系数、非零Eisenstein泛函、Atkin–Lehner、Mu模型、分布属性仍各有证明责任；未将边界非消失条件式结果扩大成一般中心值非消失。下一轮优先核验实际尖点形式输入、Rankin展开及坏处因子，继而审计分布插值。未完成原Lean重放、全局循环或公理审计。

局部XeLaTeX/latexmk退出0，2页，新增引用实际解析，无缺字、超宽行、未定义引用或重复标签；中文字体嵌入及Unicode映射通过（PostScript JP），斜体替代警告仍有。第一页已渲染目视检查。PDF SHA256 e03e0fec6ed1ce13545b9a6adae2444061d18fa023cb208799301781ade04b94，日志 SHA256 d51044230eba097d6142dc62b0f32e84406236af10bd63ede63946a4220f0936。非整章、全书、Lean内核或独立专家验收。GRH整体仍未独立验证。


## 统一合稿阶段18（v0.133）：Rankin 绝对收敛、局部因子及耗尽运输

基线 9359a7b4b99282736ff6af17d5643300a231cffa。542章新增两节，541—548章合并文件 blob 506d91cac3b89658f2b0afa49b6c648c3f46aceb，片段 blob b8604db5e9c43a8fd6e323e099a05c6f5c492fdb 与实际本地编译源码一致。保持708章，不增加文件。

| 固定源（7cbf7a0） | blob | 核验 |
|---|---|---|
| RankinMeanSquareCuspForm.lean | 24c70dce3ae0d6c9a6cffecf37c272a098e5ac40 | CF 尖点界、Parseval 与平方和 |
| RankinDirichletSeriesIdentityHeckeStatement.lean | 4ca2add1888ab4ee454c88326603802f82d1b169 | Hecke 双重级数恒等式及指数 |
| HeckeRootsNePrimePowMulRootOfUnity.lean | 158a70467bf9d31bd456bc02f1162ff481cca3e1 | 三个坏处因子 |
| RankinValuesAtZero.lean | 7631d3b9932b89d4a3757e88a6cf930ba332d9af | e+1、2e 两个特殊值及 V_l 支 |
| RankinUnfoldingPeterssonEisensteinLatticeSumStatement.lean | bbe0eaf86f05c4ad12074086895025d8f0adc058 | 实际展开前件 |
| RankinIntegralTendstoAtZeroStatement.lean | c22c272bcc84451100ebb6271032de1b7681a2b9 | 积分极限前件 |
| DepletedEisensteinProductValueNeZeroOfRankin.lean | 9dce1fd43b1c9d056b8a135504cce1d46f95730d | 主字符与非主字符耗尽分支 |
| MuModelProductValueNeZeroOfDepleted.lean | 762d6cf2b3d711cd411b6d59c874ba18f5800939 | W^2=Nγ、val'=Kval |
| EigenfunctionalAllCharactersOfAtkinLehner.lean | 431830d3dc02c247fdbcc28a947ad6cbb294e7d9 | slash、Hecke 交织、Sturm 与异字符消灭接口 |

数学贡献：lem:rankin-mean-542 在源 CF 全局尖点界下用 Parseval 给 D=C(4π)^k，D1=exp(1)D、D2=2exp(2)D，优于原3倍几何常数。prop:rankin-dirichlet-542 在 Hecke 关系和均方界下用 Cauchy–Schwarz、τ²≤d4 及 m=du,n=dv 完成绝对重排；d 指数−e−1−2s，V_l 换元乘 θ(l)l^(−2e−s)。lem:rankin-root-542 区分复根界 l^(e+1/2) 和 l 进单位性，排除 α=ζ、β=lζ、α=l^jζ，j≥1。源 Rankin 两特殊值 e+1、2e 均落在132边界非消失范围，实际 unfolding 与积分极限仍是前件。lem:rankin-dep-542 逐系数证明 U_l(FV_lG)=(U_lF)G、U_l(depF depG)=U_l(FG)−(U_lF)(U_lG)，含常数项；主字符额外因子 1−l^eχ(l)^−1/α，非主不需。Atkin–Lehner 的 det W=N、W²=Nγ、源 slz 标量 NI 因子 N^(k−2) 与乘积 det W 因子，条件式末端 val'=Kval；chapterM_of_level 的 χ 与 zm_val_ne_zero 的 χ 互逆，最终本征值 χ(l)α。未声称证明实际 Eisenstein 模形式、积分展开/权2格点和收敛及极限、slash Fourier 变换、Hecke 交织、Sturm 截断、异字符零延拓。下一轮优先追踪 RankinUnfoldingPeterssonEisensteinLatticeSum、RankinIntegralTendstoAtZero 的真实分析论证，尤其权2情形。全局公理及循环检查尚未完成。

局部 XeLaTeX/latexmk 退出0，3页，新增内部引用真实解析，无缺字、超宽行、未定义引用或重复标签。字体嵌入及 Unicode 映射通过（PostScript JP），CJK 斜体替代警告仍有。第一页目视检查；最后修订明确 l 为素数及新泛函本征值。最终 PDF SHA256 a112fe5e15c2ff69606c3bea889460db7d1c7d984577023db51b292d5301450b；日志 SHA256 a8937daa98434f80179128b89d082f191c763584e0c01d06781c4ce66e7ca523。仅片段编译，非全章、全书、Lean 内核重放或专家验收。GRH 整体仍未独立验证。


## 统一合稿阶段19（v0.134）：正则化格点和、Petersson 展开及边界支配收敛

基线 799ce7476e5a52f15bbf96c02e58d7b85826d2d5。542章新增两节五个命题，541—548章合并文件 blob 479e1e55ea69268d2fdb7c6d7e392f0960b96a3d，新增片段 blob 1ccde13b41423c55e9080420af253dd73f411aa7 与本地编译源码一致。保持原章号，无新增文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| PetIPSmulRight.lean | 0ca27605a3d75de1cbf0ab0ffc7ba108e07eaeb9 | trm、dif、lat、CF、Wt、pet（不是含额外因子2的petIP） |
| RepL.lean | 43db428f599ae9403029ae99bca3d36803eb6e7d | Kills、Mod、latF、strip |
| EisensteinLatticeRowDifferenceSummableBound.lean | efc418881583ddd30dbf01a8ad310838fa9a04c2 | lem:rankin-lattice-542，剪切与统一差分界 |
| RegularizedEisensteinLatticeSumModerateMeasurabl.lean | a4345050f274d59a694774890da4fe88d339070b | 两次差分、可测与边界收敛 |
| RegularizedEisensteinLatticeSumEqTsumOfKills.lean | a355dfbd94d7f087e6f31590bb002a6312926b6f | prop:rankin-gcd-542，绝对收敛时消差 |
| EisensteinLatticeSumGcdFactorOut.lean | 54fe9da953522f9ce4573427e0ca3c99e8925471 | 正gcd提取、全部有向本原行 |
| IntegrableOnStripUnfoldedRankinIntegrand.lean | 015feb31076e32bb7353ee725a0eb811c6b00963 | lem:rankin-strip-542，低高度绝对积分 |
| UnitStripIntegralQExpansionEqLSeries.lean | 8a7d9b5ba37a8a17ed5f5b46029e1ab370f716b3 | Gamma逐项积分 |
| IntegralCoprimeSumUnfoldToUnitStrip.lean | 635322c7d8c656aae67b23033caa581c11c376aa | 半开条带、有向行与Tonelli |
| RankinUnfoldingPeterssonEisensteinLatticeSum.lean | 02f9d241409192d988d00596cac03ef3459e1ad2 | prop:rankin-unfold-542，实际变换律及展开 |
| CuspFormCoeffSeqExpDecayAtEveryCusp.lean | 1ac560e3dfb4290facdb9da49e2787f4b1833c99 | 从CF经正规主同余群周期、可去奇点直接恢复尖点衰减 |
| IntegrablePeterssonIntegrandModerateGrowth.lean | 7b8b5617dc04750829f66e177a0ad32787a8c07c | 有限基本域逆像支配 |
| RankinIntegralTendstoAtZero.lean | 66fe59585d4b74aa34d7eb927335be662855e043 | prop:rankin-limit-542 |

数学贡献：j≥2、0≤s≤1 时，m=min(1,y)，整数剪切R=max(1,|c|,|d+ac|)，|cz+d|≥mR/2；差分统一界u=K m^(-j-5) R^-3，ΣR^-3=1+8ζ(2)。双差分由u及平移平均控制，总量2Σu。绝对求和及s→0连续性覆盖j=2，不把未正则化格点和在s=0当作绝对收敛。s>0时Kills消差两次，非主φ保证消去；正gcd提取保留符号，Γ0(L)有向下行对应唯一半开条带矩阵，无遗漏中心因子。条带低高度用CF及Parseval、τ²≤d4，Gamma积分的绝对交换；展开的绝对双重积分恰为条带L1范数。CF的全局界与Γ(L)正规周期给穿孔圆盘可去奇点和零值，导出每尖点指数衰减；Wt支集有限逆像上高度及倒数均为O(Y)，支配函数为多项式乘指数衰减，因而恢复积分边界极限。均为实际CF、MF、Wt等源前提下的纸面证明。具体Eisenstein系数列的模形式资格、权一构造和权二格点和的Fourier识别、Wt存在、Atkin–Lehner与泛函供给尚未核验；原Lean重放与全局公理审计未完成。

局部XeLaTeX/latexmk退出0，3页，源码哈希匹配，无Overfull、Missing character、undefined或multiply defined。CJK字体嵌入及Unicode映射通过，PostScript仍为JP；本次数学符号字体CMSY10的Unicode映射为no，不能声称所有字体均通过Unicode映射。第一页渲染目视检查。PDF SHA256 2e82151e2a8f3aa2f08e7b1a7a3ce683e0e5622c47d39066fd7f78328c96def1，日志 SHA256 da0b67fd5e2f5da773fa8dfceba1d13578f1d3e98a665df025350a763de42bb6。仅新增片段编译，非整章、全书或Lean编译；GRH整体尚未独立验证。


## 统一合稿阶段20（v0.135）：权一正则化、Eisenstein 模形式资格及 Atkin–Lehner 精确比例

基线 2d858448ed9c89af5bf2500d460b859eeac452f8。542章新增两节四个命题，不新增章节或文件；541—548章合并文件 blob e36b1843ce3c163acbb0da49f30aa565cb0b79d6，片段 blob 417905cc31f5b901786e212c2303636aed5715ad 与本地编译源码一致。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| SummableRegularizedEisensteinLatticeTerm.lean | a830e94e5b315d389b4e32be68e88923dcb9c96a | j≥1 双差分的绝对可求和 |
| RegularizedEisensteinLatticeSumDirectionIndep.lean | 448a19af3cf030dcfb349fe82f4615ddb263c390 | lem:eis-direction-542，含不同周期推广 |
| LipschitzWeightOnePeriodicMeanZero.lean | 1c818a1ef1b70530412a163cfa6ba14977f91535 | lem:eis-lipschitz-542，独立 cot 部分分式证明 |
| RegularizedEisensteinLatticeSumQExpansion.lean | ad3c8651b0ef42855e1ad93099b9b01c86d5ba7e | 行分组、零行常数与K_m |
| EisensteinLatticeFunctionIsModularFormCoeffSeq.lean | 64eae73afdb0c14586df2fca9c7db9043a72bfa7 | prop:eis-mf-542，格点权重及变换律 |
| EisensteinPeriodicWeightsIsModularForm.lean | abd157d25b416c06d1c177db137e9ca835233ee1 | 有限逆Fourier构造 |
| DirichletCharFiniteFourierTransformProperties.lean | d0656f67d7b79a398069cd99d0ea3f3fa3476791 | 主/非主字符与CRT Fourier 因子 |
| DirichletFourierMixedTwistMultiple.lean | 3aeb43130a82fdf2723dec42d4d2283f08749435 | 混合权重 C0=ν(−cl)/ω(aN) |
| AtkinLehnerEis.lean | 52f174106144146a48629f61186db598e07239e1 | prop:eis-al-542，格点替换及slash常数 C0/N |

数学贡献：对权j≥1的双差分用二阶导数恢复尾项 O(|cz+d|^(−j−2))，不直接消去未经正则化的二维和；两种方向和周期的差分交换，先插入后消除且均在ℓ1中。权1从对称部分分式与Liouville独立证明cot公式，零均值消去常数项，其他权逐项求导；对称行与正则化行的边缘误差O(R^(−j))。正负行配对给K_m=2(−2πi/m)^j/(j−1)!，零行定常数。有限逆Fourier及 Γ0 行向量权重变换证明源MF，不外推到未核验的其他尖点条件。CRT混合权重φ2(t)=ν(−ct)φ(at)，非零比例C0；W=γdiag(N,1)，方向(Nlc,Nd)长度l消去与(0,1)长度Nl消去等价；源slz因子N^(j−1)，精确比例C0/N。奇偶性不匹配时两MF为零，任意非零比例成立。仍待核验实际Petersson本征泛函、Hecke交织、Sturm截断、异字符零延拓、MeasMu及Euler系统上游。未完成Lean重放、全局公理审计、独立专家复核。

局部XeLaTeX/latexmk实际退出0，3页，内部引用解析。初次超宽行已修正，最终日志无Overfull、Missing character、undefined或multiply defined。第一页渲染检查；字体均嵌入，CJK PostScript仍为JP，部分数学符号字体无Unicode映射。PDF SHA256 56cfc75ab788be095c3afbbc87619f573f36e379e33724e66acae1caab68d0c3，日志 SHA256 88cd0a0dad16ec9e42433c911a0c96538a01c3800fb28af6fcec4ab90b260c0e。仅新增片段回归，非整章、全书或Lean编译。GRH整体仍未独立验证。


## 统一合稿阶段21（v0.136）：Hecke 交织、共同截断与异字符零延拓

基线 83763021dc00d2171d7527d5760b7d59b91fa9e2。第542章新增一节两个命题及本征泛函末端拼合；541—548章合并文件 blob 2bab03f19198bf3fde03a679a8a27b4f0c97eda4，新增片段 blob c41f2a299074855f2eddffc18ec5b6d5e0308600 与本地编译源码一致。不增章、不增文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| AtkinLehnerIntertwinesHeckeOperators.lean | 5a29dd3d425dcb09df7943e3714bd7bbbc1b719b | prop:hecke-al-542，共轭、陪集、字符因子 |
| AtkinLehnerSlashIsModularFormCoeffSeq.lean | e5181c8eb6adc918821489ff1d7938938e88812e | 逆字符 MF 及系数增长 |
| ModularFormGammaOneOfCoeffSeq.lean | 9f8375adb1ea84b419f1801a5a452158f3279de9 | 源 MF 的各尖点全纯性 |
| FormsOfCharactersIndependent.lean | 7ae9f606631f2a5137bdc9ca5a52f1b7bd6ed892 | 单位群 CRT 与字符正交 |
| ExistsSturmBoundIsModularFormCoeffSeq.lean | 9aba70d3aed9f70d489f0e2b64ee6b66ee7c0c41 | 共同截断的一级 norm 归约 |
| SturmSumOverCharactersEqZero.lean | c1de0a64acae56fded407f35312bc56041487123 | lem:hecke-trunc-542，总空间截断 |
| LinearFunctionalEqCoeffLinearCombinationFinite.lean | 7fff319731699f3b2de56d84bbb0c39d17cf3f25 | 有限坐标线性泛函表示 |
| LamExtendByZero.lean | 7a34759c42481cfac630e3c5807a3b3b4db2c772 | 异字符零延拓 |
| EigenfunctionalAllCharactersOfAtkinLehner.lean | 431830d3dc02c247fdbcc28a947ad6cbb294e7d9 | eigAll 的本征值运输 |
| ExistsHeckeEigenfunctionalOfDepletedEigenform.lean | 2789f840409e00404f43f0eb70020733cfa7c10a | 初始泛函 P1−βl^(-k)P0 的代数拼合 |
| ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean | f7342745bc233f2c625dc2db3a214e578d780f45 | 非零泛函的下游真实调用 |
| HalfPeterssonIntegralHeckeUAdjointStatement.lean | 419d232d1d2ec7721615c6822b048bb8c8b5e1de | 待重构的 U 伴随 |
| HalfPeterssonIntegralHeckeTAdjointStatement.lean | 998385b7c5cb662205dbf348ce5276df614eea5e | 待重构的 T 伴随 |
| SumSlashHeckeRepLowerHeckeVEigenformStatement.lean | e58dfc340b1fd7b4ce4a1496740e25b53e295435 | 待重构的低层迹和 |

数学贡献：W^{-1}MW 在 L=Nl 整除左下元的整数矩阵半群上保持整性和行列式，左上元模 N 交换、模 l 不变；由 W²/N∈Γ0(L) 得逆共轭同样保持。以 gcd、Bézout 行变换证明 T/U 的左陪集代表分类，单位根正交恢复系数算子，字符权重与 slash 归一化给交织因子 χ(p)。利用高度多项式界、周期及 Laurent 系数估计证明 slash 的 MF 资格及原 MF 各尖点全纯性。字符正交给直和，共同截断 B=floor(k[SL2(Z):Γ1(L)]/12)+1 由有限陪集 norm 和源经典一级 Sturm 界得到（一级界作为明确输入）；总空间线性泛函通过有限坐标单射延拓，非各字符单独截断拼接。新泛函 T_q、U_l 本征值 g(q)、χ(l)α。初始 P0 U=l^kP1、P1 U=(α+β)P1−χ^{-1}(l)l^{-1}P0 仍以真实伴随及低层迹和为前件，代数拼合 λU=αλ 完成。下一轮核验 Wt 存在、Petersson T/U 伴随、低层迹和，之后进入 MeasMu。未进行 Lean 内核重放及全局公理、循环审计。

局部 XeLaTeX/latexmk 退出0，2页；未见 Overfull、Missing character、undefined、multiply defined。第一页已渲染目视检查。PDF SHA256 c60322739f206f0143201417180fe15ee4639a0d202223ef42ffa4081f2b720f；日志 SHA256 3924789b7ee2ee4c847a1ba366e43466fa65156cc5f9e7573f4d68baf35cc99b。仅新增片段编译，不是整章、全书或 Lean 验证。GRH 整体尚未独立验证。


## 统一合稿阶段22（v0.137）：Petersson 权重、伴随公式、低层迹和

基线 97bfa5cc0bfe851d70826396c2fde395b56f7647。第542章新增两节四个命题，原541—548章文件 blob 0497774c36a495979883b3547cce52322f1b36dc，新增片段 blob 56259e0bd0ad178ca8718cca051630e547e6588c 与本地实际编译源码一致。不增章或文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| ExistsGammaZeroPartitionWeight.lean | 3ba51836a2adddd9af716b729ac77b970d9fd66c | lem:pet-weight-542，所有点的轨道权重 |
| PeterssonDoubleCosetAdjoint.lean | 950bc8a36046e80b9b7cf6b322463c2f2d6f8b2a | prop:pet-adjoint-542，左右分解、Tonelli、换元 |
| HalfPeterssonIntegralHeckeTAdjoint.lean | 04e5206b52f32b981c7838b706cd9a1f102af79e | T 伴随的字符共轭因子 |
| HalfPeterssonIntegralHeckeUAdjoint.lean | b0e60fc13b12c0a2e749754cc78a5309354cc7ec | U 伴随的 repL 而非 repU |
| IsRightGamma0CosetDecompositionHeckeU.lean | c5bd56bd7dbe27b8b231a785f1274a6fc49d151f | lem:pet-reps-542，坏素数右代表 |
| IsLeftGamma0CosetDecompositionHeckeRepLowerLevel.lean | 575dc86744704a94b78e7cd8ad8e03cf3e5308ae | 低层替代左代表 |
| SumSlashHeckeRepLowerLevelEqPowMulHeckeV.lean | 806fe09031d86a2533af69f3f492fb46d8db0c8e | prop:pet-trace-542，第一迹和 |
| SumSlashHeckeRepLowerHeckeVEigenform.lean | d37d2cc586220d8a2433aaeebbce6819eeb6bbe0 | 第二迹和及 l^(-1) 因子 |
| PetIPSmulRight.lean | 0ca27605a3d75de1cbf0ab0ffc7ba108e07eaeb9 | pet、CF、MF、To/Uo/Vo |
| RepL.lean | 43db428f599ae9403029ae99bca3d36803eb6e7d | slz、DT、DU、repL、repU |

数学贡献：对固定 z 以虚部下界约束本原下行、整数平移约束上行，证明进入标准闭基本域的群元素有限且非空；用有限陪集逆像并 K 及 m(z)=Σγ1_K(γz) 构造 ρ=1_K/m，保留稳定子与边界重复。双陪集伴随先插入非负单位和，对绝对值用 Tonelli，再用 γβ_i=α_jδ 的双射和 w=δz 换元，绝对积分有限保证复值交换；u=Mw、J_adj(M)(u)=det(M)/J 恢复源归一化，不额外乘 det。T/U 左代表上三角，由前文 CF 指数衰减及有限基本域逆像支配保证可积。坏素数右代表 R_j=[1,0;−Lj,l] 以 h+jA≡0 mod l 唯一确定；低层替代左代表按第二列是否为零模 l 分类。迹和 Σ h|A_j(Nl)=l^k V_lh、Σ (V_lh)|A_j(Nl)=ε(l)^−1(tV_lh−l^−1 h)，第二项利用 ED0=lI 的 slash 因子 l^(k−2)。V_l 升层、共轭系数、好素数交换均直接证明。结合136的 λ 代数拼合与有限截断，在源 Prim 等前提下恢复初始泛函；后续应核验 MeasMu 的测度构造、插值及有限系数域，Euler 系统及 Kato 消失仍未独立闭合。

局部 XeLaTeX/latexmk 退出0，3页；首轮测试壳引用占位命令有语法问题，修正后编译成功。新增命题内部引用解析，前文 prop:rankin-limit-542 在局部测试壳用明确标记的占位符，实际仓库中已核对标签存在。最终日志无 Overfull、Missing character、undefined、multiply defined。第一页已渲染目视检查。PDF SHA256 7a40d000fb95a720c5a7395ca752ad0cf806711f70fa4e56b9add9f40cf1339b；日志 SHA256 b930e98348488aae48e43f21598dff7ed1313823a74eb0b6d4a835700801e89a。非全章、全书、Lean 内核验证；全局公理、循环及专家审计仍未完成。GRH 尚未独立验证。


## 统一合稿阶段23（v0.138）：Mu 分布四项属性及统一误差

基线 73b7ea8f4a9b6ff168070ff672a4bd82372752e6。第542章新增一节、三条命题及赋值和插值论证；原541—548章合并文件 blob e8579822ebccffd6c417cecf832535d56d75d24d；片段 ce2bae536881101ca1d8c0bbbdbf7bd3a3f69803 与实际编译源码一致，不增章或文件。

| 固定源（7cbf7a0） | blob | 对应 |
|---|---|---|
| ExistsMuModelMeasureOfEigenfunctional.lean | 279fdccf36f98fb97ca108cd7079a53d3554d43f | compat/bound/field/interp |
| IterULevelValStable.lean | 255b5fb9244eebf216d8627b552eb0bd0e14be58 | 归一化稳定 |
| CoeffHeckeUOperatorLowersLevel.lean | 88d294c6fadb6156eaa5550e9695a40e35fd3011 | lem:mu-level-542 |
| MuModelProductIsModularFormCoeffSeqLocallyAlgebr.lean | 0ff68b0b87c74840292d0a2beb583a77e3fff6cf | lem:mu-product-542 |
| MuModelProductIsModularFormCoeffSeqLocallyAlgebrStatement.lean | 9e5612f9ea4fc8b54c1a3d641b1bee95599a00a1 | 层、权、奇偶量词 |
| IsModularFormCoeffSeqEisensteinProductParity.lean | e7f076d7a2efcd673ffc961ed69563b85a5f3532 | 单位群 Fourier 展开 |
| EisensteinTameWeightSecondEqCharacterSumStatement.lean | c814e0c66f4570d1aff5ffac73752d3a8f74efa0 | tw2 展开 |
| ChapterMu.lean | 453d5ea09ee3b16d2482d856b597f95d4ae1901b | Zm/mesMu/MeasMu 定义，旧 ChapterMu 的 u=ch θ |
| CuspidalUnitaryTwistsClaim.lean | aa8152dbacf89331d95c0220a639afc33b205f3b | 真实调用使用 u=hat θ，非同一函数 |
| OrdinaryEisensteinEigenfunctionalExists.lean | 88f9e2320ce505a18e9c769f26c96c59fddac62c | chapterM_of_level 与 chapterM_holds 的实际接口 |

降层使用 repU 重排 j'=(B'+jD)D mod l，γ' 左下 lC，右下 D−Cj'。局部代数权 j 的两个 Eisenstein 权 k−1−j、j+1，耗尽后乘积等于 Zm，字符 θ^{-1}ν。有限 Fourier 展开只留 η(-1)=s，tw2 只留 ν(-1)=−s；降层后由异字符消去只剩 ν=θχ，系数2/φ(N)。单位逆元降模给相容性。范数常数改为 max(0,|c_n|_l)，比源系数范数和强，独立于层数，包含 B=0；固定有限域由有限个 α、s、ζ_N、c_n、θ 值生成，不随层扩张。j=e,m=1 的特殊值 v 给误差 |2/φ(N)|_l Cδ；构造奇偶相容代表函数 f_m，δ≤l^{-m}，条件式得到 μ_m(f_m)→v，若 v≠0 则最终范数等于 |v|_l。旧 ChapterMu 写 ch θ，实际 Claim 与 measMu_of_eig 写 hat θ；明确隔离而不宣称旧定义亦获证明。仍依赖源 Prim、特殊值及之前模形式证明输入。下一步平滑分布、Euler 系统比较、Pin7 全局供给；严禁宣称 Kato 或 GRH 已闭合。

局部 XeLaTeX/latexmk 实际退出0，2页，内部引用解析，无 Overfull、Missing character 或重复标签，CJK 斜体及 slanted 字体替代警告存在。PDF SHA256 60db79fcfa0ca918a3097c5c0d72847ea41697c45e9d8968f8b600f34f6b0510；日志 SHA256 e73d40036be9e32e7f3c279e41954c113ce6eff70d10764a49719bda7a38feb6。仅新增片段编译，未作本轮 PDF 目视检查、全书编译、Lean 内核重放或全局公理与专家审计。


## 统一合稿阶段24（v0.139）：逆元平滑、Amice 截断及 Pin7 精度运输

基线 1f1bd4455e94de3188a31d1a8a6dfe03948f9ac9。第542章原位新增一节、四条命题（prop:mu-inverse-542、prop:mu-smooth-542、prop:mu-amice-542、prop:mu-mass-542）及两个源接口论证。541—548章文件 blob 5b0463672f11517a9314143cd3307477d5ca28da，阶段提交 48fe55d37ffb67ccdb519a0b6377b92d0b089c4f；原合并文件8章不变，不新增主稿章节或文件，main.tex 未改动。

| 固定源（7cbf7a0c32fca1badf05931879a37c3f8a2b03b4） | blob | 对应 |
|---|---|---|
| RhoFrob.lean | 908928623244c1b03da0dd2f3890b449fef7bf2c | Expl、Meas3、SmNz、PinOf 的完整前件 |
| ExistsFiniteExtEisensteinUnitFunctionalMem.lean | ab9c0ddf4fa8f302a58172dee6d1f621a91ed4ef | sym、nu0、逆元、奇偶、固定域 |
| SmNzNorm.lean | 6a768255aef417c10d6082af511a28ce09824d7c | 四项平滑矩乘积分解 |
| DistributionApply.lean | 7777db92f2aee50cca81ab1e597d8395dbd7953f | nu1、distribution_integral、riem0、final、meas3 |
| ExistsIntegralPowerSeriesOfBoundedDistribution.lean | 848bcb2644ee3f8361dad77e3cf2f34c3f5ecf2a | 指示质量、零层补定义 |
| NormSubOnePowThreeLe.lean | 4fb982caaa55de495ea166c2137e1b6b61e2fcc2 | amice、截断精度 q^(2r) |
| GaussSumTwistCongrOfMeasure.lean | 0893dc41e5572ebf014190d5e6150d8840eb71c1 | 单位群换元与逆字符 |
| RestrictionToUnitsCongrOfMeasure.lean | b50faf2a98ca2657c6e579727e5a97afdb937d56 | 未归一化 mass、加法 Fourier 正交 |
| HTPresNuOfPolys.lean | 6134ea64de93752c3601937abda5a42ac94bf355 | HTLawCsOfCoef、Pin7 的实际量词 |
| LawMono.lean | 16d0d6d90cb82eeeae63604ecdcb1f7987d55ddf | cg_scale、cg_cases、pinOf |
| SmoothedZetaClassHodgeTateLawStatement.lean | e6ad8e93eebb3c7bf6ce408fcdd2254b8004d2ea | 全局 Iwasawa 类及 Hodge–Tate 比较前件 |
| KatoGlobalUnitLawOfSmoothedClasses.lean | fbbb2fb7bde7a280bfff9ac0f4755b7dc1f76c01 | glue2 的真实调用 |

数学贡献：逆元与奇偶投影使原分布仅对指定奇偶函数的相容性转化为所有函数相容性（m≥1）；固定系数域保留，平滑后只需加入有限个 β_i 并乘 l^h 使指示质量整。用 MeasMu.interp（两相反类）恢复 φ=ψ^{-1} 的加权矩，误差 O(l^{-m})。SmNz 的四项矩严格分解为 N^e ψ(N)^{-1}(c²−c^(2−e)aψ(c)^{-1})(d²−d^(e+1)bψ(d)^{-1})，非零要求两括号条件，不能由原特殊值非零独自推出。Amice 系数以固定有限域中的二项式矩通常极限构造，避免超滤子；精度用 l^r 次幂中间二项式系数整除 l 及 l^(2r)≥2r 恢复。未归一化 mass 以有限加法 Fourier 正交给 l^r 倍质量，无除 l^r 的精度损失；矩非零时最终 |S_r|=l^{-r}|A|，对所有本原单位根统一。Pin7 的比较阈值 max(m₀,N₀,1)，源 c₀ 为自然数减法；保持原始字符限制、逆字符关系、Frobenius 单位、v_m 连续同余及 HTLawCsOfCoef。后者以及共同系数环扩张、Euler 系统全局供给仍为条件；下一阶段重点 KatoEulerSystemIwasawaClassStatement、SmoothedZetaClassHodgeTateLawStatement、AdmTop2 的真实上游，随后追踪局部非消失、KatoTwoW 和 VWin。

实际验证：从固定基线回读远端主文件、台账及相关原章；新增章段写入临时审计分支后回读，blob 一致，原合并文件 8 个 chapter 不变，47 个 label 无重复（提交前字符串检查），新增4个标签均存在。未将这一结构检查称为 XeLaTeX 编译；本阶段尚未执行新增片段编译、日志/字体检查、全书编译、Lean 内核重放、全局公理/循环审计或独立专家复核。GRH 仍未由本中文稿独立证明。


## 统一合稿阶段25（v0.140）：Shapiro 特化极限、统一清分母与平滑

基线 2d0f422142139d762b8f817c50e30e1653772681。第542章新增一节四条命题，原541—548章文件 blob 33928cfd06f5123488d7ab7a6bb21557bfc0d40a，阶段提交 278a8ce09d0be100908eea900993837aebc36dac。不增章或文件，main.tex 不变。

| 固定源（7cbf7a0c32fca1badf05931879a37c3f8a2b03b4） | blob | 对应 |
|---|---|---|
| ShCocOn.lean | 723b909ce10c7b770870e967ed9d6363393ff497 | ShCoc、push、spec 定义 |
| IwSys2.lean | 05a0a336e3bf3158873b13278ac419b90f22943f | Layer2、局部乘法与降层 |
| IsLocallyConstantCycMod.lean | 1e8d6b164b0405472ada182079ae64d980775ca3 | Sys、SpLink、NzAt |
| SpecCauchy.lean | d6b88987c4c1f03b77ef6c4c6438b1c052ccb7b1 | 相邻特化误差 |
| KummerScalarLayerLinkOfShapiroSpecializationAppr.lean | 19f2a8d45c497995a7404eda668c5459ea1d5f44 | 逐层近似导出 SpLink |
| ShCocWsumProps.lean | a23795b19efc0dacf68426ba435cce2051c64a56 | 有限加权类保持四项性质 |
| AdmissibleWeightedDataMonoCoef.lean | b7629541fd72f82633e37cd7a941b893ee0a3e04 | 实际 kato_eulerSystem_integrality、g3、top、统一连续性 |
| NormSubMulAddLeOfUltrametricReplace.lean | ebc7ee75f3486f40ce47897ad0a992386bbd5ea7 | glob_of_shapiro_system_noLayer、iwSys2_of_shCoc、middle_glue2 |
| TameClassLimitOfNormCompatibleShapiroSystem.lean | 06fcf7c510aa052d49e983f7dfb02296c17acc3d | TameLim.core、紧性选择共同边界 |
| RatUnramToIntUnram.lean | 88d7fc79bccbedf086b4960e0dc9870e1f8f69db | 统一清分母、秩0/1/2 |
| SmNormNat.lean | 0ea6d61cbeec5a74a04b1c13864150de43d80eb1 | sm_iw、sm_eta、sm_sp、smSys |

数学贡献：prop:es-spec-542 以逆圆分移位和纤维求和恢复特化相邻误差、统一极限、精确余循环及普通商 IwSys2；仅在分解群上要求 ν 乘法，零层唯一代表0按全定义逆元处理（e≥1）。prop:es-tame-limit-542 保留辅助有限群移位，利用固定整数环紧性选一个与 Galois 元无关的边界子列，不能声称 b_r 必然收敛。prop:es-denom-542 预选矩阵行按秩0/1/2，以非零行元或行列式统一清分母，不依赖具体余循环或后选辅助素数；有限坏处取最大，坏处外要求 W 惯性平凡且有理边界已证。prop:es-smooth-542 的乘 u_r 纤维双射保持 IwSys2，权重误差≤l^{-r}，源 d≡1 mod l 给 1−d^(e+1) 特化因子；一般字符则为 1−d^(e+1)ψ(d)^{-1}，给出 l=5,e=1,d=2 二次字符的反例，证明不能无条件删去模 l 约束。固定有限 Galois 指标与 Krull 紧性给统一有限固定集。实际 top 先用 g3、twist_clauses、kato_tame_relation_projected，再 middle_glue2，区分原始几何指数 k 与统一整边界指数 m。上述重构均保留有限层几何类、Frobenius 同余及有理非分歧等输入；没有证明完整 Sys 或全局 Euler 系统存在。下一轮优先核验 ml、IsZWc、kato_tame_relation_projected、twist_clauses 与未重构的有理非分歧，再进入 SmoothedZetaClassHodgeTateLawStatement、AdmTop2。

实际验证：读取固定基线 HEAD、台账、main.tex、原章与上述 Lean 源；原章提交后远端回读，8章不变，51个标签无重复，新增节环境 begin/end 配对及新增节内部引用目标存在（字符串检查，不是排版编译）。本轮未完成 XeLaTeX 局部编译、PDF/日志/字体检查、Lean 内核重放、全书编译、公理及循环审计或独立专家复核。主稿封面仍为历史 v0.120，阶段号以台账为准。GRH 尚未由本中文稿独立证明。


## 统一合稿阶段26（v0.141）：几何类投影同余、辅助素数 Euler 因子

基线 641ea4ab27e64dbad1c296fd52977d5fed8bace7。第542章新增一节四条命题、一般纤维推前与扭曲系数环补证。原541—548章文件 blob 628cd5a864003fde824280d0fc9b15e531f35168；原章阶段提交 5ae99f6f87958cafcc243609990ae02b97a2b65b、233bf593673ef2757785983dc85728d07e62c3bd。不增章或文件，main.tex 不变。

| 固定源（7cbf7a0c32fca1badf05931879a37c3f8a2b03b4） | blob | 对应 |
|---|---|---|
| Ml.lean | fd84a0a9ad16219f9943c0721ab3f8c1f050dd5b | ml 实际上游 |
| IsCompactIntegralCoefficients.lean | 13cb130a0cee3ccb91f624c0cf8cd66cc72de19a | mlOf2，双向相容、几何投影、固定群量词 |
| IsZetaSystemFixedExponent.lean | fe75bc0bed9e20f597f9926c6b38928251e86d85 | IsZWc、固定指数、有限精度边界 |
| SN2rho.lean | a269da7acd4da44745e4bb429a12876c8ef04ff7 | 几何纯性及投影边界 |
| SPushPsi.lean | b54a630b5278eb80cc6ce9de3d1efbfa6ce09b92 | Rel、SN2rho、SSpec、SEuler、SEulCg 的实际量词 |
| InvCg.lean | e8745fc8f9d654376a39b6fbf949aaecaaaa2b82 | sSpec、逆移位特化 |
| InvMemO.lean | a6360f6111510f8f1236a7de877e68bdf9fa4ef2 | sEulCg、精确行列式差 |
| KatoTameRelationProjected.lean | b9d39c47b0d52feed990f18a86c441517369fa39 | k=M+c1 统一在辅助素数之前 |
| PushPsi.lean | 990072c30cd6c6980673f9cc3975fedc74a796e8 | exF 一般非满射情形及 sPushPsi |
| NormEqOneOfIsUnitToZModPow.lean | 9c56de3727485e6dfa9c598c807a725ed6e3eb47 | twist_clauses、系数环根单位与普通商 |

数学贡献：prop:es-purity-542 区分环境模评价核与几何子模的 l^n 倍数，给出 B=l Z_l、pr(b)=b/l 的反例，不能漏掉纯性指数 cp；prop:es-tame-project-542 用 cp+cL 恢复 SN2rho 的完整投影边界公式，要求几何差 E 属于 B∩K_n，且所有算子及边界提升在 B 内；prop:es-euler-spec-542 以逆移位的正向换元给 p^{-e} 和 p^{-2e}，保留几何权 2e−1，除以 l 进单位 p 无精度损失，得到 Euler 因子 1−a p^{−(e+1)}+δ p^{-2} 及固定整边界。prop:es-euler-frob-542 证明与 det(W−1) 的差为 (p−1)(a p^{−(e+1)}−δ(p+1)p^{-2})，恢复 l^n 精度，但不供给 Frobenius 迹、行列式或非零性。加权统一指数 M+c1，不能按辅助素数再选。SPushPsi 一般情形按像子群的陪集代表定义 f，逆圆分移位转为目标正移位，不要求 f 是群同态；twist_clauses 利用 Hensel 根提升给任意系数环中的单位字符值及扭曲整性。

仍须核验 mlB、pur、liftH 的几何供给和 KatoClassNormCompatibleCyclotomic、katoZetaElement_normCompatible_in_lTower、kato_norm_relation_tame_prime 的实际几何范数证明，SEuler 的 Frobenius/有限坏处输入，以及有理非分歧和 Hodge–Tate 比较。IsZetaSystemFixedExponent 的有限精度见证并不假定随 n 相容，不能据此宣称整体构造闭合。无新 GRH 整体结论。

实际验证：读取基线 HEAD、台账、main.tex、原章和上述10个固定源文件；提交原章后回读 blob 一致，8章不变，55个标签无重复，新增节环境配对及引用目标存在（字符串检查）。环境探测找到 xelatex 和 latexmk，但本轮未将远端新增源同步到本地编译环境，未执行局部编译、日志/字体/PDF 检查；未完成全书编译、Lean 内核重放、公理与循环审计或独立专家复核。封面仍为历史 v0.120，实际阶段以台账为准。GRH 尚未独立证明。


## 统一合稿阶段27（v0.142）：几何模纯性、内部完备性及双指标边界修正

基线 4412485cb2fab0b25ecaa3cf4ed63c3655feb0e6。第542章新增一节四条命题和 liftH 指数补证、两种几何相容依赖区分。原541—548章文件 blob 5063233fd57df77a061b2d5ea9d80ff9f6bd6cc1；原章提交 380f7b37d8cff62644a2abaf2554c42f485a42f4。不增章或文件，main.tex 不变。

| 固定源（7cbf7a0c32fca1badf05931879a37c3f8a2b03b4） | blob | 对应 |
|---|---|---|
| MemAOfPow.lean | 4fb091ad5d287179a3e7cf124054c6643f99d9bc | mem_A_of_pow、pur 的 Vandermonde 指数 |
| Bcompl.lean | 4c7008a185070bef181484c3a592f7422dfc650f | bcompl，内部尾项 |
| PushLoc.lean | f7b4c2aa97d240fdc865a29d677a07ea301144d8 | mlB、Gd.diff、统一指数与作用连续性 |
| AdicEqZeroOfMemAll.lean | c8876c1f13154e099163325e218addbd085681a4 | mittagLeffler_algebraic、ml3 |
| LUnH.lean | 9022ef55561a0fccf5bce9b419aa1680cb509a4c | LUnH、InvH、IsTr、trH |
| TraceHeckeCongruenceVanish.lean | 260c5aeee751b12d1ba4f05cfbad6add6a07fcb6 | liftH、奇权负号和2E因子 |
| OneLeLevel.lean | 7c064633cd00d1170734bc37ba3fe718d80e7569 | 圆分塔 r 方向范数相容 |
| ZetaClassCohomologyCompat.lean | 427fe56df750cfbaa7946028b3af5d623d22c910 | n 方向模幂相容 |
| KatoNormRelationTamePrime.lean | 35e3a0a641fd1f98fbdee02457077cbff5262c28 | 辅助素数范数上游 |
| KummerCompletionNoPrimeTorsionStatement.lean | ffe09a240837967b720d5dd5b25b8ab8b150c533 | 无 l 扭元接口 |
| LocalPowerUnitsTowerClosurePropertiesStatement.lean | 8c8286727b9f4478b8bea421e993e740ef175a7f | 局部幂单位下降接口 |
| ExistsUnitEvalEqKummerClassStatement.lean | 41b781b1c88f6824230e7090cb568a2509a0afe5 | A 的每层单位代表接口 |

数学贡献：prop:geom-sat-542 用第 n+e 层 Kummer 核与幂下降证明 A 对 l 饱和；prop:geom-vander-542 由 w+1 个整数取值、伴随矩阵及无扭性构造统一纯性指数 h_w=v_l(∏_{j=1}^w j!)，给出 Legendre 有限和公式，不依赖 n,N 或 b；当 w≥l 不能把 Vandermonde 行列式当单位。prop:geom-complete-542 对齐次系数逐项构造级数，借每层单位代表恢复 A，群作用分离性恢复不变性，并用尾级数在 B 内部证明完备性，而非仅有环境模逐点收敛。prop:geom-diagonal-542 给出双指标对角递推修正边界的显式构造，依赖边界纤维推前满射而非紧性或有限生成；结合内部完备性、分离性及局部连续性恢复 ml3 的四个输出。liftH 的指数存在见证为 c+v_l(2E)，源 cL 为选择的见证，不断言定义相等；奇权和 z≡−1 给 B0+C0≡0，代表系独立性给 A0−B0≡0，得到2E因子及零层处理。mlB 统一指数 cL+h_w 及群作用的 n+h_w 精度取消。r 与 n 两个方向范数相容分别核查实际源组合，后者另需 sXiMul、Laws.red；不将两者混同。

剩余：上述纯性、完备性重构保留 Kummer 类满射/核/降层、局部幂单位下降、无扭性及评价核的上游几何接口，未重放其内核；liftH 的 h90、eb、liftL 和三种原始几何范数的 sTopRel、sBridge、sXiDist、Laws.dist/red、xi_hecke_prime_relation 仍需独立重构。SEuler 的 Frobenius 输入、有理非分歧、Hodge–Tate 比较、KatoTwoW、VWin 未独立闭合。

实际验证：读取基线 HEAD、台账、main.tex、原章和上述12个固定源文件；原章写入审计分支后回读，8章不变，59个标签无重复，新增节环境配对及引用目标存在（字符串检查）。本轮未执行 XeLaTeX 局部编译、日志/字体/PDF 检查、全书编译、Lean 内核重放、公理与循环审计或独立专家复核。封面仍为历史 v0.120，实际阶段以台账为准。GRH 尚未独立证明。


## 统一合稿阶段28（v0.143）：最终定理逆向审计，改为主链闭合优先

基线 9a30f0f9ce4d8bc70b493a46b013c98c739bf905。用户指出持续展开局部引理似乎越来越远离最终证明。本阶段改变优先级：先确定真实终点与关键切口，不再用新增章节、命题数或提交数度量证明距离。第548章原位新增终点审计节及 prop:grh-terminal-reflect-548；原章 blob 65ed62257eac6939a9f51a0a1d038035b08fca3b，提交 bf4251351734fcfc1cd55ca48399bfa112c5f79f；不增加章、文件，main.tex 未改。

| 固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| Main.lean | dbd5db70bc11b35f18fa5751216ab335321e7bfc |
| Statements.lean | 1cd1bce93344065936b2b392b23306254e0785ef |
| MainTheorems.lean | 6a542d7ce969a791fd12ce575f587e6bc29044bf |
| MainTheoremsAll.lean | dfba1103254494332179b9c893fabe94ac6a45a1 |
| MainConclusion.lean | ee340012ab19713a8acfecf8adc6a331cbc2f1a4 |
| ClaimStrip.lean | 60b3e96d81c2cb7d821d14c978b38bd9fd0d97f8 |
| CritLine.lean | 95fa4da5c50119db164aa93944d106f22fdb576d |
| RowSrc.lean | f769999ac5e49241993e5efbf81e4d2cded18acd |
| VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 |
| EveryCharacterOfLiteratureOfVWin.lean | a13ba1f8c38d4dbf2ddd809fbf9610a007936c24 |
| SiegelEisensteinSecondTermHypotheses.lean | 42abe20ee235820aaa924dbabce5e1d2c2540380 |
| TopPlug.lean | c51cb6b5bd4bf2944ace89e00a2990da16bd519a |
| ZeroFreeAllOfTopG.lean | 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1 |
| EveryCharacter.lean | 6ac769568b67f85f33565ba3e1eef7b91f53c55f |

终端目标：EveryCharacter 与 DirichletLNonvanishingRightOfHalf 的全部字符、N非零、实部严格大于1/2、仅排除主字符在s=1的量词一致。纸面证明给导子分解中有限 Euler 因子非零及本原完备函数反射，覆盖非本原字符和模1；使用经典函数方程，非新 GRH 结果。实际调用：Main -> allChi -> FinalTheorems.everyCharacter -> everyCharacter_of_row；RowSrc 的 theta lift Galois 实现同时供给 OpenLiteratureStatements 与 VwinOfRow，后者使用 OpenImageCondition、baseChangeN 和 Row；另一支 LiteratureOfVWin 传入 theta 匹配、covolume、局部参数与 published results，合为 Green、VWin 和非空 definite-side HypsAlt；TopPlug 固定 lambda=3/2、TopG、supplyChi 的 HostExW，zeroFreeAll_of_topG 依赖同一族的 FamilyClassConnected、formB、level_gm_le_on_family_scales，最后 imprimitive。不是单一 Kato 依赖链，也不是完整传递依赖审计。

新的优先切口（不是声称独立或穷尽）：I 终端反射与导子分解（经典输入下已写出）；II TopG 与分析零点排除关键估计；III Row 与局部整体参数；IV VWin 窗口、Selmer、高度；V Green、theta 匹配、covolume、definite-side 族。II–V 均未由中文稿独立闭合。下一轮先阅读 zeroFreeOn_of_tiedWin_cyc、formB、level_gm_le_on_family_scales 的实际声明和相关既有原章，提取核心估计及精确常数；对照 Rubinstein 可读稿的(M)及13项条件，但不可凭同名认定等价。经典已发表定理按准确陈述、书目及适用条件引用，无需重新证明全部基础数学；新颖主估计、非标准强化、统一常数、对象存在性、循环必须独立核查。每轮优先减少实质待证接口；只有全部输入闭合或有准确文献支撑才标记纸面闭合。原542章的 Kummer/几何/HT 等剩余义务保留，不再默认逐层无界展开。没有证据证明总体距离缩短，禁止给虚构百分比。

外部证据（2026-11-25 查阅）：https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ 报告 2026-11-21 175187模块编译与逐模块 kernel replay 通过，五定理仅依赖标准三公理，nanoda 独立检查1484729项依赖声明无错误；https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ 为 2026-11-21 Lean FRO/Mathlib Initiative 对 RH 陈述和形式证明的联合认证。Rubinstein 265页可读工作稿 v2（2026-11-22）将主要估计(M)归约到13项尚未全部展开的假设。这些结果并非本轮自行编译、重放或完整镜像哈希比对；亦不表示中文稿已证明 GRH。

实际验证：读取基线 HEAD、台账、main.tex、相关原章及上述固定源码；新增节环境配对、标签唯一性、8章不变（字符串检查），审计分支回读通过。未执行 XeLaTeX、Lean kernel replay、全局公理或循环依赖审计及中文独立专家复核。封面历史 v0.120 暂未更新。原每小时任务不取消。


## 统一合稿阶段29（v0.144）：五核心板块闭合优先，独立闭合 FormB 分析接口

基线 8e067b912375cf506e36b09e74656f00753bb27c。第578章新增完整 FormB 证明及实部1非消失引理，原章文件 chapters/573_580_mellin_regularization_topg_links.tex，blob d56e138eb1bfcd2e06c70afbfed876bf94943411，提交 4838958e61c8a583d1cacfa3ec7e150bf2f4fbf2。原8章不变，未增加章或文件、未改 main.tex。优先复用既有第562、563、569--578章，避免再次重证窗口核和 Mellin 基础。

固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 本轮实际读取（文件名与 blob）：
| 源文件 | blob |
|---|---|
| TopWin.lean | a6ac464a67f99a546566ee3a3e0fd1db1f4c2550 |
| Window.lean | 099d96fec932b03a505ea79a81c45bcc3fbf0ea3 |
| LevelGmLeOnFamilyScales.lean | de994949e6fd2d7238cfcb1c19d361ccdfe904fc |
| DivinNOfHypV.lean | 5321920359316653b7627951429a6d7555c311b0 |
| WindowInequalityOfArtinInputs.lean | c349e34925ac26b8bc76bd36e9b91562f86d6b8d |
| CoreGm.lean | 3ba7a590e84c5993882ea6c5dcf9fdbed5f07d4d |
| PrimitiveCosets/Imports.lean | 2dc9b4e690951c66ffe443e279fcada259bcce13 |
| ZeroFreeOfRpowWindow.lean | 2ed00ad3aa862f3e522686557fb8f559b17fc002 |
| ChCore.lean | 878f5077bc382426c7da988e5a375b85deeaa7de |
| ChTop.lean | ce06a34a9e0b1b332e10d3b7efb04a06e9ab77f5 |
| lemmaL.lean | 6c37aebd05121b6d68e3532d8529f0ce8357386f |
| WindowHypOfRpow.lean | dde1c159371538875c28374574ca7e452b0450d9 |
| LevelFamily.lean | d08c25d0cb674297482bec9a235401c14bfb22fa |
| landauWindow.lean | 7915058f10b33a52652290cd887cbccdc00e676a |
| poleData.lean | 1f7fdc4409d2f1185700764c51d5c17a907d76e1 |
| LandauZeroFreeCriterion.lean | 54fd0de979e0dad6ac7709ad8ecbec8a29e21872 |
| GChiEq.lean | d7abdea8d4ea78d5f4144e8781ab33dc1760069c |
| GzEq.lean | ee8161fad71e4610eef5f9a362ec6fbee4a57e01 |
| CharFamilyLFunctionNeZeroOfOneLeRe.lean | e3aaad883b956e2d45c50bdf6d58367d6f9ef109 |

本轮消除的实质纸面接口：FormB（Comparison₂.formB，包含 zeroFree_of_rpow_window、lemmaL、PoleData 的实际输出）。证明使用经典 Dirichlet 非主字符整函数延拓、Euler 乘积及 L(1,χ)≠0（查阅 NIST DLMF 25.15(i), 25.15.9）、zeta Laurent 展开（DLMF 25.2.4），明确引用而非将其作为新颖待证假设。用 3+4 Re z+Re z²=2(1+Re z)² 及绝对收敛 Euler 对数证明 t≠0 的实部1非消失，避免把 DLMF 的实点1非消失误用到整条直线。由 g=(s−1)ζ 或 L、在1差商延拓、逆字符共轭、绝对积分、正权留数与局部孤立，构造 PoleData 七项；再以对数窗口积分、尾核及最近极点二分、Cauchy 下界和指数矛盾推出有限字符族的零点排除；按 LevelFamily 的正权有限 KEPT 精确识别，得到全部 Level 的 FormB。仍是窗口上界到非消失的蕴含，不宣称窗口供给已证。

五板块状态（按实际依赖，不是完成百分比）：
- I 终端导子分解、函数方程反射：经典输入下已有纸面证明，保持。
- II 分析零点排除与 TopG：FormB 已有完整纸面证明（上述经典输入）。TopWin 小 epsilon、阈值与窗口组合已写；ch_core/ch_top 的误差链已有第581--587、589--594章论证，但真实 HostFactsS、ThinScales、RestSize、each_unit_bound_statement 的底层几何输入、强迹界和同一族 TopG 供给仍未闭合。
- III Row/Galois 参数：未闭合。
- IV VWin 窗口、Selmer、高度：已有局部构造，完整供给未闭合。
- V Theta/Green/covolume/definite-side：未闭合。

下一轮优先审计 II 中尚未证明的同一主机强迹界及 each_unit_bound_statement 的几何前提，并从实际 TopShapeAlt 找九组 Closed 的供给接口；如需经典定理则给准确出处及适用条件。禁止将 ch_core 组装本身或再做一次 FormB 称为新闭合；第211章反例的全局隔离尚待核验。III–V 并行依赖须保留；不能声称五板块都已闭合。

实际验证：读取基线 HEAD、台账、main.tex、相关原章及上述19个固定源；审计分支原章回读 blob 一致；8章、11个标签唯一、新节引用目标存在及环境配对通过字符串检查。容器探测 xelatex、latexmk 可用，但 curl 获取精确远端源失败（Could not resolve host: raw.githubusercontent.com，退出码6），未执行实际 XeLaTeX 编译；未做全书编译、PDF/字体检查、Lean 内核重放、全局公理/循环审计或独立专家复核。封面历史 v0.120 不变。原每小时任务未调整。GRH 尚未由中文稿独立证明。


## 统一合稿阶段30（v0.145）：主机算术分类与强迹预算的真实来源

基线 2e4d470c2d110b6ad37daf70db59e0c3ad3686ac。第594章原位加入三命题，文件 chapters/589_596_size_terms_strong_trace_lattice_rounding.tex，blob d3c0a90245112e525baed4dfb1148fb22a430fe1，提交 9bfc324326fc15de05e7c71dcde14bc9ad1a9dbc。不增章、不增文件，main.tex 不变。

| 固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean | 70624b10f53b29e43deb89bd9dae257403ecb61e |
| Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean | 1d1d179d111b5aa668893327264648558f30fdb6 |
| Development/AutomorphicArithmetic/PrimitiveCosets/hostFactsS.lean | 440a45819936cf0cb7fb8e81156e94b25288459c |
| Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean | cbccb968fd96afe14797b8890f4e5dc63bd11d26 |
| Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean | 7828c8b1060818fe158e23f87f1ad9e2efcf79eb |
| Formalism/SizeWindowBrackets/ChainSlopeWindows/GaloisMapComplexConjugation.lean | b08d98f83d661d021b20ccff6c405af78e9afb59 |

prop:host-facts-594：在 HostAx 的实际算术字段下，以 CRT、二次互反律、有限 Artin 映射证明 HostFactsS 七字段；尤其 d 处惯性必须同时包含非平凡元，取 CRT 单位 1 mod Qq、−1 mod d，并由 d≡3 mod4 排除恒等。该局部接口已有纸面证明，HostAx 实际主机供给仍待证。prop:trace-budget-594：MatSF 的逐指标小量以 E=exp(−x^(eps/8)) 统一放大到 dB=E²,eB=2E²，etaB=5x^(−CH)+3E；从指数级数直接证明统一阈值，得强迹预算≤6b≤K x^eps nT a。源 linkCore 的 K=max(Cd,0)+Cc+Cs+C1+Cl+6，nT≥1 来自 ChosenTT。强迹标量条件从 FrameF 真实输出得到，不应重复独立假设；不从弱 ErrWindows 推出。prop:ram-share-594：由 RamRank_at 的真实秩公式与 T≥b≥3，Bernoulli/有限等比和给亏损≤2fr/b，含 r=0 分支，b=exp(x^eps) 与 f≤x^5 给统一平方根指数衰减。RamRank_at 本身保留。上述数值证明不构造 FrameReal_at、BesselId、MatKF 或真实格子；需要 LinkDIV、LinkS、LinkIRR、NuFull、MuRank、LatF、ChosenProviso、ChosenCode 等实际输入。

五板块进度：I 终端经典归约保持；II FormB 保持，HostFactsS 的有限算术接口已有纸面证明，强迹标量预算及 RamShare 的数值机制已给出，完整 ch_top、CoreAtH、TopG 仍未闭合；III Row、IV VWin、V Theta/Green 尚未独立闭合。下一步应聚焦共享几何输入 LinkS 的 HS 估计、LinkDIV 的 BesselId/真实格子秩及 RamRank_at，而非继续重复指数吸收。完整各板块未闭合，禁止以本轮局部贡献冒充 GRH。

实际验证：实时 HEAD、台账、main.tex 及原章读取；上述六个固定源文件读取；新增节环境配对、标签唯一性（12）、8章不变、审计分支 blob 回读通过，均为结构检查。本轮未执行 XeLaTeX 或 Lean 内核重放、全书编译、公理与循环审计、独立专家复核。第211章反例的完整隔离仍待审核。封面历史 v0.120 保留。原每小时任务不调整。


## 统一合稿阶段31（v0.146）：分歧秩自由模型及两素数消扭

基线 8adbd2ca27125fdc8e41f601e956980340fce617。第605章原位新增三命题一引理，文件 chapters/605_612_ramification_compression_hn_valuations.tex，blob 50236027c5d0108bbacb9a0d88dbeb13f5150f6e，提交 c4b6586c04f11f0fdae28c53beea14272f37bad7。不增章、不增文件，main.tex 不变。重读原第594、605—612、613—620、636、637—644、645—652、668及205—212章所在文件，确认已有 Bessel 拼接及数值误差推导，避免重复。

| 固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| Formalism/SharpRestriction/GlobalSchurBounds/LinkPk.lean | 08b8ac2f5a183e2547b8c4adf5865a82f026f5ca |
| Formalism/SharpRestriction/GlobalSchurBounds/FiniteModelOfAdmissibleTransports.lean | f9db57bb1ea4a0403aa3a37787d7f7eb1fc2a830 |
| Formalism/LocalToGlobal/GlobalTheory/GL6/RamifiedRankEqFinrank.lean | 4fc3290eb21caeafed89581dc5cad61ec4aaeb45 |
| Formalism/LocalToGlobal/Columns/AtTRank.lean | f11cd917b493c2088a93003eb3335e45f2c337a5 |
| Formalism/LocalToGlobal/GlobalTheory/GL6/DiagonalSlopes/SlopeLineRamifiedFormula.lean | 84ca3a5c417a50ed94ab43fbe293e9c3b94f55fe |
| Formalism/LocalToGlobal/GlobalTheory/GL6/DiagonalSlopes/GroupActionMulSingleEqDilation.lean | 9ebb38068e905d75711d5bad68050b7ea87a0717 |
| Formalism/LocalToGlobal/GlobalTheory/GL6/DiagonalSlopes/EqOneOfCoprimeTorsionTwoPrimes.lean | 06315f457270095a6167d1312f48360379b1a09c |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/KerJoinS.lean | 7cdbf400afaa3828fb518c78277ea1fd55e0948b |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/LinkSFinal.lean | 6cc13624e00a505c30d297e38d95f7292040c040 |

prop:ram-free-model-605：以自由类轨道代表、零纤维蕴含构造实际 intertwiner Theta，单射与有限维数相等给满射，不要求原字典已经纯置换。prop:ram-rank-exact-605：将每个自由轨道的函数空间张量分解为常值线和零和空间，以各坐标平均投影的交核精确计算秩，得到 d_u (T−1)^f=d_u^S (T−2)^f，覆盖 T=2、空指标、零秩，给非自由平凡单点反例。lem:prime-to-p-torsion-605：剩余上单位三角（对角为1）矩阵的 p 幂阶与 DVR 的首次非零赋值二项式展开排除素于 p 的扭元。prop:double-coset-free-605：固定双陪集先由正规化及有限阶模 U 得有理稳定子幂为1，再利用两个不同 type prime 的局部消扭与嵌入单射，得到 δ∈U；各 diamond 局部非零 T 扭功能用 Bezout 排除非平凡乘子，证明乘积群自由而非仅各坐标自由。

依赖减少：在真实 Forms0 自由模型供给成立时，RamRank 可直接由上述秩计算得到，不必要求 product_first_zeroth_parts.ConclusionOnFamily 的全部斜率/长度/crystalline 比较结论。源 freeT_0 实际经 admissible_stabilisers_of_compatible_forms、splitAtT、diamond_elements_of_split 及自由模型构造。仍待独立核验真实 Forms0 族、admS 平凡稳定子、GLev 的整矩阵及上单位三角识别、真实 diamond 存在性，故 RamRankF 尚非无条件纸面闭合。BesselId 的 BuRational、KerSide 统一 V 与非零 a 及行列针映射仍待证；第636、668章的拼接不重复。LinkSFinal.theoremS_link 的实际四个 KppOff/KppDiag/ClOff/ClDiag 分支及 S30/A30 计数输入保留，下一轮应优先核查这些真实估计和 Forms0 同一族供给。

五板块状态：I 经典输入下终端归约保持；II FormB、HostFactsS 条件接口、强迹数值机制保持，RamRank 的有限轨道代数和双陪集消扭有独立证明，完整 TopG 尚未闭合；III Row、IV VWin、V Theta/Green 等完整供给未独立闭合。未消除的几何输入不得改称已证明。

实际验证：读取实时 HEAD、台账、main.tex、相关原章及上述9个固定源文件；审计分支新增节回读，8章不变，13个标签唯一，新引用目标与环境配对通过结构检查。未执行 XeLaTeX、Lean 内核重放、全书编译、全局公理及循环审计或独立专家复核。第211章反例完整依赖隔离仍未完成。封面历史 v0.120 保留。原每小时任务未修改。GRH 尚未由中文稿独立证明。


## 统一合稿阶段32（v0.147）：LinkS 退化非对角分支的几何与 Schur 证明

基线 d319486a36370f03c807cfadc2d37436e9e709a8。第700章原位新增三命题，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob 3b9b3cd69f1b3b9a16021a646e2eb1433cb73dab，提交 a255701543bce3d1fa926f2e206dc0ff8aa402c2。不增章或文件，main.tex 不变。

| 固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| KloostermanDiagonalOfConditions.lean | ac40c2950e2f29f484e7d580c64d1d44732a46f8 |
| DiagCLC.lean | d6d0b5f00353b667f340233cbacc08111120bd8c |
| ThmSOwn.lean | a38627e2c6d69c1a56c31507dd3981dda2597e7a |
| PairsDegCutCOfSteps.lean | 2584fc1e976ef43f74c9e067c4ac280f018b0c1a |
| KppOffCOfSteps.lean | 7ddf12d27c05a060679b37e64cfc5c2136c82ff1 |
| DiagCL.lean | fa7dec6d60ea45bdd99e01ed2e39ad8af6e37592 |
| RowsOther.lean | aaf5c0210f26d701b19d98ccd15c7b8b7cf6c212 |
| RowsConc.lean | 33aa2cac882fa5e1f0e6472274e570655235aa64 |
| SchurNFCOf.lean | 0f389346e17371fd9a09a45e645f645b8d042850 |
| KappaOffDiagonal.lean | 9180a63c81a83047a57dc4d4a9fd113205995186 |
| FixedDecomposition.lean | fc9dcbb39dd931eb68dfa7b03b2f9033349a02cb |
| SchurCoreA.lean | a9bded43ee61ee2b7c86d57c90a039755286b2df |
| ClmEqZeroOfSpan.lean | 7d2d6c44105366af1d7995ff9da1f869f0c7a5f6 |
| NormAdditiveCharacterTypePrimeEqOne.lean | ed946f56239c4740058490e32e820e6fccba1b1d |
| SubOneMulVecFix.lean | 07bcd7d8103ee687015731b8345e49f25b0edb4b |

prop:deg-frame-stab-700：在真实 CplxNF 前两项及双曲框正交补输入下，修正两正定框架进入共同固定子空间的正交补；第二框架与第一框架相差的余项位于 S∩S^perp，保持 Gram，K* K=I。构造共同稳定子在正定子空间按 M 作用、正交补恒等，两个压缩矩阵为 M、K* M K。无需将不定空间中的零范数向量当作零，亦无需独立假设源第三项更强的交空间结论来完成此矩阵计算；但前两项正规形、WfrSpan、LeviTens、代表酉运输仍需供给。prop:tensor-schur-700：内积乘积与张成推出坐标插入线性，以 Q=J*PJ' 切出一个不同局部表示，Q pi'(C) 为未扭曲交织映射，Schur 消失后恢复 P=0；源 adm7 的局部不同参数由不可约性及双向低权支配反对称证明，不可把任意不同标签当作不等价。prop:orbital-cov-700：保留实际轨道积分换元不变性，以秩一算子共轭与 Bochner 积分交换恢复协变或非平凡组合字符消失。固定源实际 CovariantRepresentationZero 仍依赖 AvgCore、RHaarRel0、ShiftCore、FixNormC 等群测度输入。

实际 KppOffC_holds 由 FixedDecomposition.kppOffC_of_steps0 拼接；对于不 relevant 的项用 LemmaVC，relevant 且 G=0 的项用协变、SchurNFC 逐项消失，再由有限块及 HS 嵌入恢复零算子。相同词不能使用此消失（恒等交织反例）。KppDiagC 的实际界为 d_u^S exp(-kf log k)，需要 PairsDegCutC 幅度可和、Gauss 界与 Gram 正性；DiagCL 另需 RowBig/RowNotScalar、RowNG、RowMain、IdOne 及 DiagNumC。LinkS 尚未无条件闭合，不将上述三条条件式数学证明称为完整主估计。下一阶段核验实际 CplxNF、轨道换元、对角幅度和 S30/A30 计数；不重复 Schur 代数。

五板块状态：I 经典输入下终端归约保持；II 的 FormB 与有限算术、秩、强迹及 KppOff 部分机制已有纸面证明，TopG 整体供给未闭合；III Row、IV VWin、V Theta/Green 完整供给未闭合。真实未证接口不可标记为已消除。原第211章反例完整依赖隔离仍未完成。

实际验证：读取实时 HEAD、台账、main.tex、相关原章和上述15个固定源文件；新增节环境配对、12标签唯一、8章不变、审计分支 blob 回读通过（结构检查）。本轮未执行 XeLaTeX、Lean 内核重放、全书编译、公理或循环依赖审计及独立专家复核。封面历史 v0.120 保留。原每小时任务未修改。GRH 尚未由中文稿独立证明。


## 统一合稿阶段33（v0.148）：CplxNF 正规形独立线性代数义务闭合

基线 d38b80eb7c14e46483ba5071e3752e5a18d0d241。第700章原位新增一引理、一完整正规形定理、一扩域命题，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob f764ad2a7be0948ca0df294a255aa4e5afe511d6，提交 ab9533c0ba0e4274f3f33886336d14d7461174b5。不增章、不增文件，main.tex 未改。

| 本轮读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| Formalism/FlagUnipotentLattices/MemOfOrthogonalAnisotropic.lean | bfe4673a2fc741b79d560890f57b36145a2e73bb |
| Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/ExistsHasLeadingCoeffOfMemSpanBelow.lean | e84b8180de977e0157635e27d4ec9ab457463b14 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/CplxNF.lean | 901a87d2428e40e337410a4a173551162614fe81 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/SpanAtMono.lean | ead426100cac23c628243983824be450f70a04cb |
| Formalism/SharpRestriction/CuspSpanNormBounds/KappaEndpoints.lean | f41d3d7dace19d5a35c6fff40b0cdf82ad50b237 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/KappaOffDiagonal.lean | 9180a63c81a83047a57dc4d4a9fd113205995186 |

lem:flag-step-700 对照实际 LieN、DPsi 和 Relevant 三个定义，从斜 Hermitian 楔映射 Y_v(y)=B(y,v)x−B(y,x)v 得共同 LieN 及 DPsi 首项，逐任意 t 缩放 v 后取 t=bar d 得 2d bar d=0，借双正交补证明旗标推进关系。thm:flag-nf-700 覆盖 I 非零及零两支；非零支通过有限逐级推进与末向量不在 X+X' 的事实证明最高指标一致、共同系数比例与交空间的尾段基；零支先排除 D_r=0，再用可逆交叉 Gram 与行列变换求共同负向量，零范数余项由真实 Aniso 排除，而非误用正定 Cauchy–Schwarz。统一证明 D_j 非零、比例范数、共同张成空间的维数及根基、两交恒等式与两和恒等式，包含空旗标 r=0 和 j=0。prop:cplxnf-extension-700 用有限坐标的 K 线性基证明矩阵核的扩域，并运输交、和、正交补到每个无限位。此前 CplxNF 独立线性代数证明义务已消除：在实际旗标/Relevant/G=0 条件下不再另设 NormalForm、NFRat 或 CplxNF。源 nfH/nfF/nf_rel/nf_G/nf_pos 与 nfRat 的接口对照已写；p_posX 等真实结构的供给尚未逐层审计。并非整个 KppOff 或 LinkS 无条件闭合。

五板块状态：I 经典输入下终端归约保持；II、V 共享的 CplxNF 正规形义务已给完整纸面证明，KppOff 其余真实几何与积分输入未消除；II TopG、III Row、IV VWin、V Theta/Green 整体仍未闭合。下一轮优先核验 RHaarRel0、ShiftCore、FixNormC 的真实轨道积分换元，继而 PairsDegCutC 及同一族 S30/A30 计数；不重复正规形或 Schur 代数。第211章反例完整依赖隔离仍待审计。

实际核验：实时 HEAD、台账、main.tex、原章和上列六个固定源文件读取；新增节审计分支回读，8章不变，16标签唯一、新引用目标及环境配对检查通过。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理与循环审计、独立专家复核。封面仍为历史 v0.120；原每小时任务未修改。GRH 尚未由中文稿独立证明。


## 统一合稿阶段34（v0.149）：轨道群正规化、紧因子分解、Haar 换元与有理逼近

基线 53dc5881470762404e513d81e77692e00b9b6c36。第700章原位新增七项数学结果及协变分支合稿，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob 2cf4400acbc791d9d42a23c6883eb206830489fe，提交 d52ace23d2ecef19ccaf4618965c4387b1183ff3。原章数不变，不增文件，main.tex 不变。

| 本轮实际读取的固定源（7cbf7a0c32fca1badf05931879a37c3f8a2b03b4） | blob |
|---|---|
| FixedDecomposition.lean | fc9dcbb39dd931eb68dfa7b03b2f9033349a02cb |
| CovariantRepresentation.lean | 54070e52dae5a5ff61c082239b2847ef9d386c93 |
| ShiftCore.lean | 458d18e0b23a4f9e3fd1cd5c2c0d2526488b9c2c |
| NinfConjIff.lean | 023c390dda05aeec97ac0689f750e9835ad1de20 |
| HaarRelevantTerms.lean | 560deffbd0552ec5047d4614097d1448900f68af |
| CountableConjSub.lean | dddeaf181e528f09bf6f5d1f16ac0eedb8cd9f76 |
| HaarPushforward.lean | de0f18a00253d3038132ffe1b7d221ed5d6a04fb |
| MapConjOfBounded.lean | 11f53c752f0b1044d28f336c12ef49ee05673eef |
| NilradicalLatticeZMemSpan.lean | 13367dd1415a215d8d0c46f8b0219ff0bd0b47ce |
| RCocompactPfMain.lean | 6205b2b5e71b37f22b1dcfb9b6fc43a4dbe54d93 |
| LsSetresAvgW.lean | 6ad8227542217751744b09338b9c4ef1156e491c |
| RCocompactPf.lean | 7cba141c9c34b08943451998b49a502eebf96bf4 |

prop:fixnorm-700 直接从 InN 三条件和 RatLink 证明共同固定子正规化轨道群 R，及实际无限位闭性；prop:fixdec-700 复用 v0.148 正规形和真实双曲框，从 S^perp=L⊕I 分解 h=kn，k 为紧酉因子、n 属 R，证明 (n−1)I^perp⊂I；lem:orbit-haar-700 由闭离散余紧格子的可测基本域与右平移证明双侧 Haar/反演不变，利用正负整数幂的同一紧界证明紧因子的共轭比例为1。thm:shift-core-700 不假定 h 正规化 Γ：以 ν(Ω) 的有限严格正值、两纤维质量相等、Tonelli 和 Fubini 证明 h^{-1}Ω 的可积性及积分等式，覆盖全局几乎处处可测版本。thm:avg-core-700 用 Γ\R 上字符积分和双重积分证明非平凡组合字符消失。prop:ratapprox-700 对 CM 扩张的实际 F 线性核用整基、迹配对及舍入构造统一坐标逼近常数，不依赖 P；prop:cay-cover-700 以实际层乘法、伴随及 RatMem 为输入，逐层令 y=γ^{-1}xc^{-1}，得到有限层终止的余紧覆盖。真实 relevant/G=0 的协变分支合稿明确区分组合字符非平凡（AvgCore）和平凡（ShiftCore，左乘 A_h 的可积函数），最终得 A_h P=P B_h。

独立推导义务：FixNormC、RClosedC、FixedDecompositionZero 的群论机制、Haar 共轭、ShiftCore/AvgCore 及 RatApprox 已有纸面证明；RatMem 和真实格子的离散性、NLamNinf、ChiTrivialC、PsiInfChar、WfrSpan、LeviTens、FundExistsC、OOIntAllC、NonRelCharC/LemmaVC 等结构接口仍须核验。RCocompactC 的有限层证明依赖 RatMem 和真实滤过识别；RHaarRel0 及 KppOff 全部上游尚未无条件闭合。不把这些结构供给隐去。后续直接追踪 RCocompactPfMemSteps.ratMem_of、RCocompactPfMem.ratMem_holds、ConcreteLevelAdelicSubset.ROsub_discrete、NilradicalLatticeZMemSpan.nLamNinf_holds 和 ChiTrivOut.chiTrivialC_outright，已检索到声明但本轮未完整读取证明，不记为已验证。

五板块状态：I 经典输入下终端归约保持；II、V 共享轨道积分的独立分析及群论机制已有纸面合稿，尚缺上述结构供给及对角估计；II TopG、III Row、IV VWin、V Theta/Green 仍未整体闭合。第211章反例完整依赖隔离仍待审计。原每小时任务未修改。

实际核验：实时 HEAD、台账、main.tex、原章、上述12个固定 Lean 文件已读取；审计分支章节 blob 回读，8章不变，24标签唯一，新节引用目标与 LaTeX 环境配对检查通过（字符串结构检查）。本轮未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理及循环审计、独立专家复核。封面历史 v0.120 保留；GRH 尚未由中文稿独立证明。


## 统一合稿阶段35（v0.150）：真实轨道格子统一分母、离散余紧和非相关字符

基线 4f89c6d4c32611a191c43377695ede40bb97d175。第700章原位新增七项数学结果及格子字符接口合稿，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob 4efd2d6f57f09f4af13b56711b6a90403a3ed7e6，提交 5b45269a5ddb804e039e6aa3b6509c8cc93c5fa9。不增章或文件，main.tex 不变。

| 本轮读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| RCocompactPfMemSteps.lean | 87ae0758b68a7e5f726c397c4b6ac30c9826bb03 |
| RCocompactPfMem.lean | d1d898ad98fed637639cd705b0a2b84d5f9c36c4 |
| RCocompactPfMemIsom.lean | b623060043d1312f9cc14713074bcb15b70a090f |
| RCocompactPfMemFlag.lean | 5d8f7a448a347f015d6b9afe5b9b225841e207da |
| RCocompactPfMemLat.lean | 9af78119ef94fd174f60895bc4876b60f67b36e5 |
| RCocompactPfMemConj.lean | 1d286eb9eab3f5916f78a87b9acd3b80765f3ba2 |
| RCocompactPfMemPt.lean | 812ad796b8845323eb7a47c3a8041a55111b2686 |
| ConcreteLevelAdelicSubset.lean | cb515ff8f9b9602e89b8225f2296457b4cef89ad |
| NilradicalLatticeZMemSpan.lean | 13367dd1415a215d8d0c46f8b0219ff0bd0b47ce |
| ChiTrivOut.lean | 92428a21199b7ced5f427930337466ced63a8963 |
| ChiNHomPf.lean | 2187eee92cf529af8bf8eebeb42dca5dd65f5da7 |
| VanishNConj.lean | b7f6ea6a14a3d3844095a79c9a959ebb5dbb3775 |
| NonRelCharCHolds.lean | 6772b8154293fdb4c5cd432758789a68ced13c3a |
| UnipBasis.lean | 738ec8bc337303663af38ffe1982037b985e8fdd |

lem:orbit-lattice-den-700 从满格子有限生成及张成证明 pO^n⊂Λ⊂q^{-1}O^n，并以正逆差矩阵保证格子相等。prop:ratmem-den-700 显式选 d_i=2b²p_iq_i、d=c0²d1d2，控制原 Cayley 及其代表共轭的两套格子，统一分母在选择 Z 前固定；共轭斜 Hermitian 及 Cayley 多项式交换。prop:orbit-pattern-700 采用真实 lvk 等级 e_a=a+1、中间 Wsub=rS+1、f_a=2rS+1−a，证明 InN 与降层模式双向等价（逆元在 X 上单位三角，配对控制 f 列），Lie 元同样，Gram 与逆的反对角分级保证伴随保层，覆盖 rS=0；中间 Wsub 包含负末向量，区别正定 Wfr。thm:ratmem-700 组装五个 Mem 接口，通过同一有理等距矩阵的对角 adelic 嵌入与 B_v 坐标给 RatLink 及 Mv 精确值，从 ROinf 定义得到真实成员性；结合 v0.149 RatApprox、有限层 Cayley 覆盖证明 RCocompactC 的纸面推导。prop:ro-discrete-fund-700 用代数整数范数非零至少1排除所有无限位坐标严格小于1的非零元素，真实格子保持元单位隔离；以可数小开集最早命中构造 Borel 严格基本域，证明 RODiscreteC/FundExistsC（不宣称全 G 上有限质量或 OOIntAllC）。prop:nlam-transport-700 用双曲对偶向量显式投影正交补，保留环上证明，恢复 NLamNinf/NLamNfin 与 Γ⊂R。prop:psi-nonrel-700 给首根坐标的乘法加性、实际 PsiInfChar，非相关时取共同 Lie 元 Y、δ=两首根和之差加共轭、s=g0/(2 N∞ δ)，有限指数 exp(sY) 产生实际 R 元且组合字符精确为 −1，不误称此元必在 Γ。

由此在真实 HidaSetting/Full.rowsOK/代表 RatLink 结构条件下，RatMem、RCocompactC、RODiscreteC、FundExistsC、NLamNinf/NLamNfin、PsiInfChar、NonRelCharC 的独立代数群论义务已有纸面证明。与 v0.149 Haar 和换元可合用。ChiTrivialC 的有限位共轭等式及全局字符乘积公式的拼接已写，但 NilradicalConjLevel、unipotent_in_level、同余字符乘法域与 psiProd_all 的实际归一化尚须独立证明。OOIntAllC、FoldOKC、LeviTens/WfrSpan 及实际结构供给仍待核验，KppOff、LinkS、TopG 尚未整体闭合。下一轮直接处理有限位字符与可积性、对角幅度，不重复有理格子或 Haar 换元。

五板块：I 经典输入下终端归约保持；II/V 共享真实轨道格子的独立群论链明显缩短；II TopG、III Row、IV VWin、V Theta/Green 仍未整体闭合。第211章反例完整依赖隔离未完成。原每小时续推任务未修改。

实际核验：实时 HEAD、台账、main.tex、相关原章及上述14个固定源文件读取（部分长文件按实际相关声明摘读），审计分支章节 blob 回读，8章不变，32标签唯一、新节引用目标和环境配对通过字符串检查。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理与循环依赖审计或独立专家复核。封面历史 v0.120 保留；GRH 尚未由中文稿独立证明。


## 统一合稿阶段36（v0.151）：有限位层字符与全局乘积归一化

基线 ffc965c8c380ec78122049e91a39571962e0e4dc。第700章原位新增三引理、两命题、一合稿定理及真实解析供给定位，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob c90ea040e6b48261e422ee7f1192e824ceb594df，提交 f6633b34cf89a7a274046871a671703c3943f18e。不增章、不增文件，main.tex 不变。重读第701—708章所在文件（blob b75044c7646de668c1d2bc3bc8361109166f94b0）的章节结构与局部衰减尾部，复用第702章同余逼近。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| HermitianETransportInvariant.lean | f04ac05788191fd5a12f12b016a05523918fd3bc |
| ChiNMul.lean | 5b58e36f85e9159fcf8bf82ee538acab676a2aa7 |
| NilradicalLatticeZMemSpan.lean | 13367dd1415a215d8d0c46f8b0219ff0bd0b47ce |
| DdTraceCore.lean | 4cce30683395f0930896900b539ca339ea378a83 |
| PsiTrCore.lean | d52c482203f3e99a48e536af98d2038c6fde5a2a |
| VanishNConj.lean | b7f6ea6a14a3d3844095a79c9a959ebb5dbb3775 |
| ChiNHomPf.lean | 2187eee92cf529af8bf8eebeb42dca5dd65f5da7 |
| DoubleCosetSingleUnfolding.lean | 16c471a66e633ca07826c68c05fde00dbc4619ea |
| SlabFinal.lean | 7a9f1dfa8cc1bbfe5e4b19567a051a7698ab9988 |
| SlabMajPtPf.lean | ddbed597dc59d0c42626a9754a792e398e1cbf44 |

lem:trace-dd-char-700 从 F/Q 不同理想的迹对偶及相对迹整性证明扩张理想 ddS 的逆对绝对迹整；以有限位 CRT 同余逼近和真实 psiEf 对角乘积字段恢复 PsiTrCore/PsiDd。lem:finite-root-dd-700 用 aaD(a)=ddS^(a−rS) 与非零分式理想可逆性证明相邻根系数在 ddS^{-1} 的有限位扩张中，末项用 z∈L0，故 psi_B=1，覆盖空旗标。lem:bez-cong-char-700 同时证明格子模 g 与加法字符的互素分母消去。prop:ncong-char-700 在 K∩NCong 的参考框降层同余上构造乘法字符，逆元用逐级旗标解出，交叉项由 (x−1)(y−1) 降两层而消失模 g；不将剩余环当成域，也不要求载体在更小 K2。prop:level-char-transfer-700 用 GoodC、整配对、显式双曲投影、C² 清分母及 Bezout 证明参考 e/z/b 差分与首根和的字符相等，补齐 unipotent_in_level 的数学机制；中间块根由实际配对整同余消失。thm:orbit-chi-trivial-700 对同一 RatLink 有理矩阵根和 q 识别两个位字符，使用 psiEf_rat 字段恢复 PsiProd；列运输 h x_u 及格子保持给 NilradicalConjLevel，实际载体 unitriangular ξ 和 FrameTie/ModGAt 给 NCong，在 K∩NCong 的共轭不变性下得有限位字符相等，再用乘积公式得到 ChiTrivialC。均为真实结构字段下的纸面推导，不另构造 HidaSetting、FrameTie、ModGAt、理想幂与全局字符字段本身，也未完成其全部传递审计。非相关 LemmaVC 结合 v0.149 AvgCore 与 v0.150 NonRelCharC 后，仍须 OOIntAllC。

解析主链实际定位：DoubleCosetSingleUnfolding.ooLintSumC_of_parts 由 SlabCoverC、MajPtC、RInvC、CountC、NeatKu 给 OOLintSumC；SlabMajPtPf.pointwise_majorant_by_columns 以有限列和及常数1给主控；Slab.ooLintSum_of 使用 FoldOK、fold_l2_bound_c、slab 严格覆盖及有限位 K2 的正体积，有限列与格子索引求和得到总非负积分有限，而不是逐项有限即总和有限。已定位但未完整读取 SlabCountPfFinal.countC_holds、SlabCountPfLeviGlue.levi_finite_index、PoincareSeriesInner.fold_l2_bound_c（不记作本轮完整核验）。保留 LeviFinC、SlabCoverC、FoldOK 及实际局部衰减、复现输入；下一轮集中证明这些实质条件，随后转向对角估计。OOIntAllC、AbsConvC、KppOff、LinkS、TopG 尚未整体闭合。

五板块：I 经典输入下终端归约保持；II/V 共享的有限位字符及格子组合字符义务有纸面证明，真实结构及解析供给保留；II TopG、III Row、IV VWin、V Theta/Green 仍未整体闭合。第211章历史反例传递隔离未完成。原每小时任务未修改。

实际验证：实时 HEAD、台账、main.tex、相关原章及上述10个固定 Lean 文件相关声明读取；审计分支章节 blob 回读，8章不变，39标签唯一、新引用及 LaTeX 环境配对通过字符串检查。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理及循环审计或独立专家复核。封面历史 v0.120 保留。GRH 尚未由中文稿独立证明。


## 统一合稿阶段37（v0.152）：正定 Levi 有限指标、真实纤维重数及轨道绝对展开

基线 01c7fd4af17bb0b51bc05fe3f4f4c5f049abac3d。第700章原位新增三命题、两定理，文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex，blob fee22e658dda2da79eda314fb74e047082f932fd，提交 980c8a93d6615a3cb077633df3ad1f6a7d6b8566。不增文件、章节，main.tex 不变。重读原645—652、677—684、685—692章相关内容，补充第652章明确保留的绝对双陪集展开，而不重复已有单列折叠界。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| SlabCountPfLeviGlue.lean | 34c7a31f4c13279e509df7edcc5837698f735bdf |
| SlabCountPf.lean | fdf27acfaec60d0818ef62bdf8c8f38401111f6f |
| SlabCountPfFinal.lean | 617b7a6ccc8bfba02d401f93d7859ff8656e3dfd |
| SlabMajPtPf.lean | ddbed597dc59d0c42626a9754a792e398e1cbf44 |
| SlabCountPfLeviAlg.lean | bc5fe1558d6bd96ec49e6efc79e6d27072eb72aa |
| SlabCountPfLeviWFin.lean | a3310c889a8cf144bb3bf4756872c285996f56ce |
| SlabCountPfSratZ.lean | 373c87ac44a1c0ee9e532d7d23fed570af1d4902 |
| SlabCountPfLeviPos.lean | 35aced942b1a9c6a75fd5a4daa4ef6e7fa11ae55 |
| SlabCountPfLeviSteps.lean | 8aba3c10362fdb74fe2a94a6f3309a527c2a48ab |
| SlabCountPfSteps.lean | 52a45b099eb608ddc59f0f81d16f9e13797ade27 |
| PoincareSeriesInner.lean | eb472f3c376a19bf3530feb8860f722e7473354a |
| FoldL2ComplexOf.lean | ecf9a311ab61852be3fb3508a5c0ccc8fcb41913 |
| ComplexDoubleCoset.lean | de22d3cc1eb23183a4152be13867ec23665c0863 |
| FoldDCUnfold.lean | 5302a1d721a2fb65d876d7d99af910a78b088384 |
| DoubleCosetSingleUnfolding.lean | 16c471a66e633ca07826c68c05fde00dbc4619ea |

prop:levi-positive-lattice-700：各无限位的 r+1 个正交负向量耗尽负惯性指数，W 在全部无限位正定，CM 绝对迹带因子2；L_W=p_W(Λ∩X^perp) 有限生成且张成，Minkowski 正定椭球与离散格子相交有限，等距元由有限个基像决定，故 LeviWFinC。thm:levi-fin-700：商 X^perp/X 上固定负直线，正定分量的表示是群同态，其格子稳定子像有限，核为 NLam；从实际像选代表，再用固定 σ0 运输两格子，得到有限 F(Λ1,Λ2)；空运输族取空集。RatLink 与有理基补的坐标单射恢复 SratZC/旗标下降。prop:slab-fibre-700：同一 δ 纤维中以 b_i=a_t^{-1}n_m、σ_i=b_i0 b_i^{-1}，编码为 (Λ'_t,f_i)，同编码推出 b_i b_j^{-1}∈N'_t，借实际 GTerm 唯一性及横截面唯一性得 i=j。M 为所有有限格子对的 F 基数和，不对全部 t 假设有限。两列模长通过有理提升与右 K2 相位消去，恢复 CountC 的独立纤维机制。prop:fold-absolute-700：共同复现紧集、FoldOK 加权积分下，用右横截面分拆得到 ∫_{F_S} f A_g=∫_{F_Γ} A_f A_g≤a J I'，再对 S'\Γ 分解 S'r^{-1}s（s 属于交群的右横截面），Tonelli 得所有双陪集非负轨道和有限；复值由同一绝对主控展开。thm:oolint-slab-700：正交基对偶列及酉性给 MajPtC 常数1；有限列折叠乘积在 F_S 上有限，经支持上的严格 slab 覆盖及正有限 μ_f(K2) 得 sum H_{ijρ}≤a_i J_i I'_j/μ_f(K2)，对同一 Λ 用真实纤维 M 及 RInvC 展开，base 单射后得 sum_t J_t≤M/μ_f(K2) sum_{i,j} a_i J_i I'_j。逐项 Bochner 可积及绝对算子和随之成立。此为 OOIntAllC/AbsConvC 的独立积分推导，保留真实 FoldOK、SlabCoverC、NeatKu、GTerm 唯一性、列构造与实际结构供给，不把条件式组装标为整体闭合。

未消除的关键分析义务：FoldOK 的实际局部 Bessel 唯一性、加权衰减、紧核复现；IUnfold 的 MultPoly、SCompact、Weil 等真实上游；SlabCoverC、gterm_eq_of、实际列字典供给仍需传递核查。KppOff、KppDiag、LinkS、TopG 未整体闭合。五板块 I 经典输入下终端归约保持；II/V 共享 LeviFinC 及轨道总和的独立推导已有纸面证明；II、III Row、IV VWin、V Theta/Green 均未整体闭合。第211章历史反例的完整传递隔离仍未完成。原每小时任务未修改。

实际验证：实时 HEAD、main.tex、台账、原章及上列15个固定源相关声明已读；另一次 SlabCountPfLevi.lean 路径请求404，改用实际存在的 LeviSteps/Alg/WFin/Pos/SratZ 文件，不计该失败请求。审计分支 blob 回读、8章不变、45标签唯一、引用目标和环境配对通过字符串检查。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理与循环审计及独立专家复核。封面历史 v0.120 保留；GRH 尚未由中文稿独立证明。


## 统一合稿阶段38（v0.153）：局部标量归一化、权间隙及真实 slab 覆盖

基线 6dd00c15af77a5d2ea4b82647009ad52182bea92。第708章新增一引理、一定理、三命题（局部复现及衰减运输），第700章新增一引理、一定理（slab 覆盖）。保持原章数及 main.tex，不增文件。第708章文件 chapters/701_708_integral_approximation_local_wu_decay.tex 最终 blob 43f36d761e760205ae36ccda3decdf3dfab0297c，提交 d2b8e725efdd216ba74a3568987f277b16ea772b 及 7abc2e955e7923cf26b9878b83bca710ef040fa3；第700章文件 chapters/693_700_finite_levi_cayley_unipotent_lattice.tex blob a44277d1c994fa20e9e0ed539510f5b259f20790，提交 136a4c381ae969d2db1c08a04b8cb9dc579863fa。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 | blob |
|---|---|
| CompanionTheory/.../LocalUniquenessReduction.lean | c9503f25d86343b890c80731e7aa054959b7c46e |
| CompanionTheory/.../CoefWeightedLocHolds.lean | ad81c8545a7ddc4e1206f202a52bc230aae45afa |
| CompanionTheory/.../LocScalar.lean | aeddb088f342370c26a5bd2f72db523144639c27 |
| SlabCoverPf.lean | 5982f78150246f0b581aeb7c56f514a371b8e4c0 |
| SlabCoverPfLam.lean | 9c2fcec4aca16c35f17496d9dd4110fcd8c310e6 |
| CoefLoc.lean | 019cf3a57521ba8bfa6ff2aa22b3396ee7b94d6e |
| CoefLocGap.lean | c5a7a0c56abd1f6a42d15fa1c945976b32a66ed6 |
| CoefWeightedG.lean | 9fc25bb0bf891659eb99f20c83a8370a64511a46 |
| CoefIntVG.lean | 9617f83b738362984dc367ae0d6d20842832d1a1 |
| CoefDec.lean | ba330e1797239e197959fadec0491df12a2cbd96 |
| BesselNVGapPf.lean | adf2874705bd5491737294aed2b9f87cf82ce4f0 |
| ScWlocExists.lean | 42c6f42eb17217ca3914358a74cee04f2ade3463 |
| FactsDS.lean | 72a5de45aaa94f5237f4d85a7eb9ea57df073ab9 |
| ReciprocityTheory/.../BesselVectors/Closed.lean | 77a98d080577cfac9a6952c359373ff8851a8425 |

lem:quot-right-invariant-708：用归一化 Bruhat 密度与真实 Weil 公式证明左不变函数的商积分右不变，不将密度测度等同于商测度。thm:local-scalar-idempotent-708：利用 0<L<∞ 的局部 L2、P∈L1、Schur 正交 P*P=P，Tonelli 给 ∫||W||A≤L||P||_1²，选 W 非零且双卷积绝对可积的点；双重积分与保测剪切分别得 c²W=cW，故非零 c=1。消除第706章标量归一化的独立义务，真实形式度、Weil、P 的 L1 仍为输入。prop:cayley-gap-708：实际 n=2r+k+1、R=r+1、t≥n+5、M=n+2Rt、h=2M³+t+3，异号间隙大于 h；8√(2q0)(N+2nq0)≤96n²R≤2M³<h，npq+1<h；N=4n²√(2R)，严格核对阈值。prop:coef-dec-weight-708：由实际 CoefDec 的径向估计得到衰减指数 h/(8√(2q0))−N>2nq0，并用体积增长充分条件证明环带积分收敛；真实 IntegrVGA 径向积分及 Casimir 系数估计仍未独立证明。prop:bessel-proportional-transfer-708：真实 UniqGap 线性关系在光滑向量上消去非零比例、紧支撑核与坐标映射、商测度 cS 的正确倍数、权指数降低；不构造参考 W0。Fact BesselNVGap 不是新发现的公理：实际 FactsDS.factBesselNVGap 已核查调用 TopClosed.besselNVG，Closed.lean 以 besselNVG_of_nv nvAll，nvAll=nv NVHTop.intS 提供，后者是下一轮真实目标。WlocExists 由 nilpotent_chart_exists 与 HCReprodDSm，UniqGap、BesselOfW、真实 Casimir 衰减和 IntegrVGA 仍保留。

lem:slab-rat-lattice-700：矩阵核及嵌入单射下降无限位旗标；有限位水平群保持格子给原有理格子保持，反向由 NOinf、RatLink 与 NilradicalConjLevel 提升，恢复 NRatLam、NLift、GFInfInj。thm:slab-cover-700：先有限 Levi 双陪集再用幺幂强逼近调整到 aρK，后用 NOinf 基本域及有理提升调整无限位；唯一性借 LevelDec 分离 Levi、NeatKu 消除 Levi、NRatLam 与严格基本域消除幺幂元、GFInfInj 消除全有理点；恢复 SlabCoverC 的独立群论推导，保留 NDense、RatLevi、NeatKu、KsetSplit 等真实供给的传递审计。v0.152 OOLintSumC 仍须真实 FoldOK、SlabCoverC 上游及 GTerm 唯一性，不将条件式组装计作整体闭合。

五板块：I 经典输入下终端归约保持；II/V 的局部标量归一化及 slab 覆盖机制已有纸面证明，TopG、III Row、IV VWin、V Theta/Green 均未整体闭合。优先追踪 NVHTop.intS、nv、BesselNVGOfNv、Casimir 衰减和 IntegrVGA，继而 KppDiag 实质估计。第211章历史反例完整传递隔离仍未完成。原每小时任务未修改。

实际验证：实时 HEAD、main.tex、台账、相关原章、上述14个固定源相关声明已读；两原合并文件各8章不变，分别48、14标签唯一，新节引用目标与环境配对通过字符串检查，审计分支 blob 回读。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理与循环审计、独立专家复核。封面历史 v0.120 保留；GRH 尚未由本中文稿独立证明。


## 统一合稿阶段39（v0.154）：Casimir 主子式衰减、真实径向体积、幺幂负幂及轨道复现

基线 8f2e427ee663c8843a64a72478dbe5b108c65453。第708章原位新增三引理、三定理、三命题，实际九项结果。文件 chapters/701_708_integral_approximation_local_wu_decay.tex 最终 blob 60431af98398c4640e8679b36d1f431a6106c735；两章稿提交 1b45e06fd29de9c1d6ba7546b5441d1a3e781401、96ae100dc85a5c30ae0e424d56868916f1ef516e（均为同一第708章文件）。不增章、不增文件、main.tex 不变。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 的 33 个文件（部分读取相关声明） | blob |
|---|---|
| NVHTop.lean | 580b3a0604196f66b4e3ab581e4acccd5d40a430 |
| BesselNVGOfNv.lean | 89c9ab6ffaac8c4b40f8fbb8dd1f2b9ed2482bc5 |
| IntegrVGA.lean | 0e1511f699ed420f756a9bde38a690bf898907a7 |
| LaplaceOperators/Imports.lean | 6bd216ede28cab7e946add4b5a209e265d821bc7 |
| IntSOfSIntFin.lean | ea32ddf7ac31bd9c0a4f473cdac4cc6b224c1b5b |
| IntegrableOfDecayVG.lean | 224cca3b1f8a7ae8652dae20c0d31392b37c299f |
| StepIBase.lean | a82276a3875727e3a65a1c10e5879c162583e72c |
| LaplaceEstimates/ImportsAlt.lean | 21e87ac696f99a62802e770f6216c11144953d95 |
| SignedIdentityColumns.lean | 6f5604f31794f978a4fcd51384e131940316704f |
| PsiGelfand.lean | 31a78d0f7b09bfdccdfcbc2f939365d919763fb5 |
| JSIntFin.lean | 54dad1f9d78345927e7069467206208c8bd7de78 |
| SIntFinA.lean | 45e8c9f2eadc8db7387df09399157192a1116725 |
| ParitySignEqGapSign.lean | 797d9569d176062c086d3e437e10a5022e5b86f7 |
| NIntAtZero.lean | e4b35c68a84e59a64edb51276b5dac539ef1c4a7 |
| SharpIntegralGNOfStructuralFacts.lean | bb24f5e7e199642db97565dd1a2f602c19b157b1 |
| TransportInt.lean | 5206efd5b0b223b5d0740792735dec2133abca07 |
| GapStep.lean | 01f3b65e0a67c9998ad4f41c1fa019e528c1d106 |
| NIntStep.lean | 671043f55eb53c1ac1da2f85e9e2fd4b57bef8d5 |
| E0EqSingleNhFst.lean | dcc8728487749b7d457f66a273ec8cf9f779fc2b |
| NHeisInt.lean | 650932c2d28ead7234b5b4bce86c6656da3b9cc9 |
| PsiMExpFormula.lean | ae9dae8a65a42226854bb97e93d87ca9917d808a |
| Integr.lean | ed69c997aa4598668e94c4a93ad5f617594b865f |
| PhiDecayCore.lean | e5ac2e0eeb6a5a64e1d9fa0e7dc03091e77da672 |
| IntegrA.lean | 2630a56139a4fb53d2a3ef2c94f1297db9c66462 |
| HaarPolar.lean | 686ef7846b5f6ce4dd9435e33a1d4fd7a9f115d1 |
| DecALogLower.lean | c2277bba71a180dabf08e32fd5e8755a14e56b79 |
| DecSum.lean | 16676f34e47dbb793cd53c52b98cce9752bfe094 |
| DecMoments.lean | 4ff84d8f4620985237223a77fe6be7500982c965 |
| DecPos.lean | 6af484874f08340b8259d39f32052326c98aeffc |
| DecLog.lean | e27b92594919b984a51f2cf7af736d9ff65e34d3 |
| LongWeylElementSquare.lean | 44956f1b3e753ee4ee15e1873eebb0e28a1c220a |
| OrbitIntegralAbsConvergent.lean | 831c44acb8dec579ef9b9b65efd1157b1572a193 |
| ReproCoreStatement.lean | 96eb737dbe2f57b677654b323e58f3534743e7bf |

lem:lead-moments-708：Cauchy–Binet 与主子式在零点一、二阶导数给概率质量1、均值0、方差跨块平方和及秩界2q0。lem:logsum-708：三阶 Taylor、Jensen 及 log(1+z/3)≥z/4 给 tV/4。thm:casimir-phi-decay-708：权差望远镜与同号零条目给 sum Δν V≥h||Y||_F²/2，最终恢复真实 1/8 常数；末主子式恒1，不要求末权非负。prop:casimir-operator-decay-708：紧群不可约最低型投影平均用 Schur 与迹给恒等归一化，正算子序 0≤A≤BI，保留精确范数上界，不多引入维数因子。真实 CoefDec 的 anyF 最低型嵌入识别、PsiGelfand 的 Casimir 方程、光滑性、Gelfand 字段仍须核验。

thm:unitary-vol-growth-708：同号列空间的实维数2nq0，签名保型方程给 ||g||_F²≤n+2||gP||_F²；两列框落在半径1/4 邻域时相对群元落在固定紧球（源 smallRV 精确常数 (5/2)√n+1/2）。左乘的实 Jacobian 为1，双重 Tonelli 给实际 Haar 球增长 O(R^{2nq0})，二进环带完成 IntegrableOfDecayVG。故上一版保留的径向体积条件不再需要独立假设；较尖锐 HaarPolar Jacobian 的 n√(2q0) 指数未以较粗界冒充。

thm:nilpotent-negative-power-708：从实际 Nset 的首列、中间块及保型方程直接写出 H(y,t)diag(1,A,1)，唯一递推；Heisenberg 左平移剪切及 A 实行列式1给乘积 Haar，互不重叠条目给 ||g||_F²≥||A||_F²+||y||²+t²，分配两个严格指数得到 b>r(2r+2k+1) 的负幂积分。prop:intS-orbit-power-708：紧正定稳定子与固定左右平移只引入有限常数，覆盖 Mult1.S0.bS 与 Lap.S0.bS，恢复真实 SIntFin、IntSStatement、NVHTop.intS 的经典分析核心。HaarOn 类型桥接、实际结构字段传递审计保留。prop:orbit-repro-absolute-708：群负幂积分 b>2nq0，三重积分由 ||s||_F^{-a/2}||g||_F^{-a/2} 主控；固定紧邻域上的统一主控给连续性，Schur 及 Fubini 给实际 ReproCore 复现。lem:nonzero-quot-l2-708：非零连续且范数等变的函数用非空开集、Weil 和 Haar 正性推出商平方积分非零；仍需先证明非零点存在。

实际 BesselNVG 传递链：NVHTop.intS=IntSOfSIntFin.intS_of_sIntFin(JSIntFin.sIntFin ...)，Imports.nv=nv_of Base.stepIBase step hIS DecDeriv，ParitySignEqGapSign.nv_of 使用 GapLap→StepGap、初始 t0、walkStep、TransportInt.transport_of，BesselNVGOfNv.besselNVG_of_nv 还调用 sigZero 和 psiAll。故本轮消除实际 Casimir 衰减数值、径向体积、幺幂负幂积分、轨道复现分析义务，但未证明 StepIBase 初始非消失、StepDown/StepUp 的严格传递、DecDeriv 全部导数界、sigZero、BesselAll 表示论运输及最低型识别。下一轮直接处理这些非零性接口；不再重复绝对积分估计。

五板块：I 经典输入下终端归约保持；II/V 的 FoldOK 真实局部分析若干关键估计已有纸面证明，TopG、III Row、IV VWin、V Theta/Green 均未整体闭合。第211章反例的传递隔离未完成。原每小时续推任务未修改。

实际验证：实时 HEAD、main.tex、台账、原章及上述 33 个固定源相关声明读取；审计分支回读 11184 字符的新节、8章不变、24 标签唯一、新引用目标和 LaTeX 环境配对通过字符串检查。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理及循环依赖审计或独立专家复核。封面历史 v0.120 保留；GRH 尚未由本中文稿独立证明。


## 统一合稿阶段40（v0.155）：初始 Bessel 非消失的高斯分析及完整有限权路径

基线 f92ce5353ab72f40dcae338d4fd1fb7ee2c27819。第708章原位新增九项结果（二引理、三定理、四命题），最终 blob 7c24d1241dde0cb2ab1465b0fef5a25e9ac1ef21；章节提交 77e7acc4d7ed66fb0a4483364f9a202b745147e2、8723e838217d188b92c2ae80fb96301948a8cdfe。保持708章、main.tex 及文件数量。修正 v0.154 本章 IsMu 的符号文字：真实定义 μ=λ+ρ，ρ_i=(n+1−2i)/2（一基）；原 μ_i−μ_j=λ_i−λ_j+(j−i) 的估计正确，衰减结论不变。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 的 35 个文件（相关声明） | blob |
|---|---|
| Assembly.lean | f3d8db5f89adef427cfb19b005e29380e9b324df |
| StepDown.lean | 80b6b9fc387b66b213036b9a770a19d194de3b86 |
| StepUp.lean | cd8b418105918863176f05bbe2ebf2e5da99ee35 |
| StepIBase.lean | a82276a3875727e3a65a1c10e5879c162583e72c |
| B6.lean | 9d8acdb9b98469c203d02346a74b20eff675cfad |
| B5.lean | 28816b52158776a67525d0fca7a8cce1d811a980 |
| B3b.lean | 4f65139cff60b06cb782070602ff937b2830ea3f |
| B7a.lean | 28b6803393ad037ab26b201f0809937cbccf4ec1 |
| UnipotentExpHaarSqrtBound.lean | 0a9d2805319cb62acd30f9e698fb468f89fa3b74 |
| LaplaceFoundations/ImportsAlt.lean | 020370cf8f88db1624f75040b96564189373e665 |
| LieExponentialMajorantHolds.lean | 9403a401aa5085b8cd0336944691aaea7d81248a |
| Laplace.lean | 286dcc530b947dc930bdff3f0209e8b43041a420 |
| LaplaceEstimates/Imports.lean | cf07fc158ef1377fea09e19c95f204803e6dfec1 |
| StepDownStatement.lean | cc4d81c1427e62953bc4f252b6bdda2b6b082412 |
| MatrixCoeffBoundsImplyBound.lean | d25ae47e1b5871a1cc3484d3a3cd98bf11edf9ed |
| RaisingLoweringNormIdentities.lean | 3e357db75dbd194312c0377f4e6100d4f145a5dd |
| LowerStepStatement.lean | c11e37e543a4b0ba69e9803402b0b1f122ebfc59 |
| SumGammaNnMinus.lean | 61b4a13665df1823e245d3cb5ada3d6d16387d5c |
| CapIdx.lean | 308c30a631aaef4db01c99429fdee7c492d9f28a |
| OneParam.lean | decfe1005dae1b76f5974b663ee3202d7d2c2b4a |
| PsiCoef.lean | 82cead20cabcd53c5e59fc2da6580c23a74b4228 |
| ToL2EqZeroOfEqZeroOnUJset.lean | f602c8bb267e31ec9510e7126d0998478b725f8c |
| ParEpsQOf.lean | c25bb8bf3ecb6de91872e3d3ec15de6e4e06ab17 |
| Walk.lean | c66562edd257e6b439b17189e62dffe4e6851d3d |
| FinFub.lean | 8c93a6d81e726940d78779212f475b56272da50d |
| NoncompactLoweringNormSmall.lean | 73601d7be6e0b32d1de45a588227b4f5689f2d4e |
| DoubleSumDiagSplit.lean | 74434047b5a23f59aad68f9f3408d0461206228a |
| IsHWSmooth.lean | a873e58ad7053e1aea721f9e7a0b594bb642b25e |
| AssemblyStatement.lean | c19b5a07ce3cf6621d9a7ad2201578cd08bf4dd2 |
| WalkEnds.lean | 4e29bea93cd9960c90ddb1a041ce10362a4f8a13 |
| RsParLamMinus.lean | 550424bef29dc5b64f1e0b2de94fdffdb95a017c |
| InterlacesULt.lean | 7004071f2fecd7589cf4d7211b83cb7f1fa09dce |
| IsClosedKset.lean | 73bd51b2d83cb5386fb26637145b54abe4ab9400 |
| OneLeNoncompactRankParabolicSign.lean | 6cd4ed100c857ad1bc6c32cc7cde4054f2eefa20 |
| EquivariantL2Space.lean | 0bc8d68142a1ae20b741566717c2f973dc1a0c2a |

lem:hw-casimir-norm-708：gl_n 交换关系、符号伴随及紧正根消失给两根范数恒等式，Casimir 期望值完全平方给非紧负根平方和固定常数。prop:hw-uniform-708：真实 InNP、InLL 及任意矩阵作用的统一 C√t 界，恢复 b2Id/b2。thm:tangent-gaussian-708：以 t^{-1/2} 伸缩，按 InLL/NP/NM 分解，无穷小伴随移项及共轭二阶余项产生一阶常微分方程 U'=(√t L(Y)+s L([Y,Y_m]))U+O(t^{-1/2})；纯虚线性相位消去与积分因子给真实 qForm 的 e^{-Q/2} 极限，误差常数不依赖表示随 t 变化。lem:exp-nil-haar-708：实际 Nset 递归块给幂零三角旗标；exp/log 有限多项式、伴随与逆、BCH 分层三角 Jacobian1，恢复 b4 指数 Haar 和多项式逆界。prop:cayley-majorant-708：幺幂 g 和逆的迹均 n，极分解给 ||g−I||_F≤2ρe^ρ，结合多项式逆界及 ρ≤1、ρ≥1 两区间得固定 c log(1+||Y||²)≤min(ρ²,ρ/√(2q0))；真实 t/2 Gap 给 (1+||Y||²)^{-ct/16}。thm:gaussian-nonvanish-708：t log(1+x/t) 单调、固定 T 的可积主控，极限推出 Re B 正定；实对称白化、正交对角化、经典一维复 Gaussian 及 Fubini 得非零极限，t^{d/2} 精确伸缩，所有充分大整数 t 非零。prop:base-whittaker-average-708：实际紧型限制下 Schur 正交恢复 (dim π)^{-1}，真实 PairingProperties、LamT、PsiFor、Link 供给时合成初始 BesselNZ；保留这些表示与算术输入传递义务，不宣称 StepIBase 无条件闭合。prop:finfub-nonzero-708：目标投影复现式与 F 的 1−a 权界下，用 b=(a−1)/2 及 ||s||^{-b}||y||^{-b} 控制三重积分，Fubini 保持至少一个平移核轨道非零；finProj、quotP/M 的实际构造保留。thm:lamT-walk-708：HC 格点、前 k 位 rhoC/rhoN 根计数、仿射最低型与 t0>4B+2+2|hNeed| 的大间隙供给；先将后段 j=1,…,2r+1 升 jt 步，再从右向左降低前段 N_i=u_i−1/2−L_i 步，逐项证明严格次序、异号间隙及半整数墙避让，准确总步数 t(2r+1)(2r+2)/2+sum N_i。Walk 与 LamT 的独立数学机制已证明；实际 StepUp/StepDown 仍保留。

真实非消失剩余：evalP 在 ω−1 处、evalM 在 ω 处的 Capelli 小行列式分别产生 prod_j(u_j−λ_s−1/2) 和 prod_j(u_j−λ_s+1/2)，r>0 另有非零 Whittaker 字符根因子，r=0 用 whittakerZeroStatement；需证明 capelliB、nnPlus/nnMinus 特征空间恒等式、实际 quotient 与 finProj，及其微分 DecDeriv 主控。初始 b1 的 Cayley 配对、PsiFor/Link 代表实现及紧型供给仍须核验。优先实际 Capelli 代数和目标表示商；不重复高斯、体积、负幂、参数路径证明。

五板块：I 经典输入下终端归约保持；II/V 共享的初始非消失分析与有限路径义务取得纸面证明，TopG、III Row、IV VWin、V Theta/Green 仍未整体闭合。第211章反例传递隔离仍待完成。原每小时任务未修改。

实际验证：实时 HEAD、main.tex、台账、原章及上述 35 个固定源相关声明读取；审计分支 blob 回读、新节 12810 字符、8章不变、34 标签唯一、引用目标及 LaTeX 环境配对通过字符串检查；未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理与循环依赖审计及独立专家复核。封面历史 v0.120 保留，GRH 尚未由本中文稿独立证明。


## 统一合稿阶段41（v0.156）：Capelli 非交换代数、Euler 特征多项式及目标非零商

基线 d9fdc103946bc669dd883bcbc29dbdb4385d0488。第708章新增十一项结果（含条件式定理），最终 blob ccb62dd40ca2e052612dc5d7ca7e59652591a854；章稿提交 25b628bc8ce221b1809c47830db7658c00ec7cca、ac528d629f9099ea32e78fa4d73152eb18ef7b1a。保持708章、main.tex及文件数量。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 的 31 个文件（相关声明） | blob |
|---|---|
| CapelliIdentity/WhittakerZeroStatement.lean | 7bffd0c534f9c9d3f8be91049d9f2e5df0541630 |
| LaplaceEstimates/QuotP.lean | a07ee813e91eb1c4c2efd71e0c1dd15ff75e4ae6 |
| LaplaceEstimates/QuotM.lean | 7bfa9093858959c95719eeb9563cde93bddf76c3 |
| LaplaceEstimates/FinProj.lean | b424058920ba576d5809d8f993f6653362be7012 |
| CapelliIdentity/CapelliWhittakerZero.lean | 600a64cd8b0ed1c19b94c5f1f635d43ad01b013f |
| CapelliIdentity/Tensor.lean | 0624a1db339299289664da7b704cce3e830f1a1e |
| CapelliIdentity/Central.lean | ead3259ed5e60de3fd991f63316b9a490357685d |
| LaplaceEstimates/QuotMA.lean | 6b2780a1444ffdcbb0aee994a4d77e957f9be3bc |
| CapelliIdentity/Expand.lean | 16c2ec0d5a11c4f2889d965ac523d59530f2ee9c |
| CapelliIdentity/RowCol.lean | f3f1c250add1bbdb5d857b57af41409c68cc3f59 |
| CapelliIdentity/ColAnti.lean | e72cab9ab08c4d8ffd0ba256338db693c631c2e9 |
| LaplaceEstimates/QuotPA.lean | 86c95b979f12dcbc0269ddf2a78fc0b1ac46bda9 |
| CapelliIdentity/RowColA.lean | f07743ea073244b35189bcf8ebb7828b5b129682 |
| CapelliIdentity/RowAnti.lean | 6a6bbba7866516f57fce8409812edb63de822c01 |
| CapelliIdentity/BasicCycleRangeLastCastSucc.lean | b792f72a035c0336fdd73ab810e52234012ad105 |
| CapelliIdentity/CapelliCentralStatement.lean | 7dd8a988a9cda60e33154e8dc92e01c078799df7 |
| KTypeLemma/ExistsCommutingProjectionImage.lean | b05cbec430f04431989f30ec56eec176c5f05633 |
| LaplaceEstimates/ReproducingFormulaClosedInvariant.lean | 129303563bcfadb22521b567bfce749cdeba6348 |
| LaplaceEstimates/CapVal.lean | b4627395df445e7bc53fbd48ca264cd523b32883 |
| LaplaceEstimates/ImageLeClosGen.lean | 16a168262a4f8e792ed5b7cdeda95333c88eb18d |
| KTypeLemma/ThreeAddLeGapBound.lean | e357d7f85aa276edcdfe383285094ba1f1b003a2 |
| LaplaceEstimates/ClosedIrreducibleLowestTypeData.lean | e75e04a1eb7d8751f9fa47e61a40ffc51adc4834 |
| CasimirCoefficients/TopContDiffOn.lean | b4372ddd9a6a789177127d3fd9373f4974dc3901 |
| CasimirCoefficients/ChainHSlice.lean | 7ec5e25537e1b32a2e0ec7a9c81691182035291b |
| CasimirCoefficients/PsiMLocal.lean | 2729addf517c732e9e0e3858705a479bde26fcd9 |
| KTypeLemma/QuotientHighestWeightTensorStandard.lean | 6cedcc198262838985192a334e78e23e6a947611 |
| KTypeLemma/ConeNorm.lean | a26405d1224e6d946ee5f72c13e8a4652bfe9c82 |
| KTypeLemma/K2V.lean | 0a45364f625c06970422afaa3130ace6707df262 |
| KTypeLemma/K2Vd.lean | 3b9f68a8f93fee212aab034f4cb4cb651bdd340f |
| LaplaceEstimates/ExistsOrthogonalProjectionInner.lean | 1886f7ab9faf4e192151777b2709b5d1520e5848 |
| LaplaceEstimates/ToL2CongrOnUnitaryBis.lean | 73f3597859c96d24c7fac6f30f090556a171b81d |

thm:capelli-minors-708：从 gl 交换关系证明相邻两列的带移位二项反对称；置换配对得列交替、重复指标消失；列移位 x−j 与行移位 x−p+1+i 用反代数、协变交换子和全部删行删列求和抵消，严格得到 M=N。未使用普通非交换 Laplace 展开。prop:capelli-central-708：协变式在完整指标上消失，中心性及全最高型标量乘积；明确不能把紧最低型当全最高型。thm:capelli-cofactor-eigen-708：重复行列零及首行/首列展开给 nnPlus/nnMinus 两特征方程，标准与对偶张量 Casimir 分别为 C2+n+2A、C2+n+2B。cor:capelli-characteristic-708：在中心特征值已供给时，用形式变量多项式的左代入（算子系数保持在右）直接消去余子式矩阵，证明 prod(A−θ_s)=0、prod(B−θ'_s)=0，不需有限维、自伴或 Verma 多项式假设。互异根 Lagrange 分解、目标 Casimir 差值 ±2λ_s+1 精确恢复。

thm:capelli-whittaker-708：严格块上字符，先右端 r 列、再左端 r−1 行、最后首行末列，恢复 (-1)^k κ C_D(x−r)ℓ，κ 为真实 2r 个简单对的乘积（跨中块 r−1→r+k）；r=0 用相同行列子式。紧最高权标量在 ω−1、ω 分别为 prod(u_j−λ_s−1/2)、prod(u_j−λ_s+1/2)，本轮真正证明小行列式恒等式，不把真实框及微分等变当作已证。prop:capelli-phi-central-708：前导主子式负幂在 −L 的下三角根上消失，对角权 μ，行式从末行逐项得到 prod(x+μ_i−(n−1)+i)；GL 内共轭不变性及紧平均逐阶微分给 psM 中心值。PsiMLocal 局部公式保留为真实输入。prop:capelli-val-transfer-708：用实际最低型系数等式及局部公式，中心算子差向量处于闭群生成空间且正交于全部群平移，故为0；中心性传至全生成模。与特征多项式推论合用消去 K1V/K1Vd 的独立代数义务。

lem:capelli-kfinite-lift-708：有限词长层紧稳定、交织核的有限维正交补保持紧作用，最高型提升及源一维条件下共同最高型线。lem:root-cone-rigidity-708：反单调 λ 与正根锥 β 给 ||λ+β||²≥||λ||²+||β||²，恢复 cone_norm。thm:quotient-nonzero-extraction-708：真实 quotient 输入(a)目标最低型存在、(b)共同最高型线、(c)闭包 K 有限识别下，以正交补投影消除其他像，证明 W∩φ(Z)=0，选取基原像得到 Y'→W 同构且 Y'∩Z=0；保留 k3V、k2V、data_kfin_le 等实质表示论条件。prop:finproj-reproduction-708：Schur 正交、L² 左平移强连续、紧邻域 Fubini 得点态复现，缩放 α=Cd/||f||² 恢复实际 finProj；ClosedIrreducibleLowestTypeData 的 rigid_universal、data_unitary_equiv、isDS_sigLam、形式度仍需真实供给。

下一阶段：直接追踪 k2V 的 LowestKTypeLink、LowestKTypeVectorExists、lowestKType_tensor_lift、lowestKType_trace 与标准/对偶权锥、一维性；k3V 的 Bochner/Schmid 最小权下降，data_kfin_le 及 DecDeriv、tMap_spec/per_spec 真实各阶导数主控；PsiMLocal、框架简单根非零仍保留。不要重复已经纸面证明的 Capelli、初始高斯、体积、积分、参数路径。本轮并未完成 StepUp/StepDown 整体闭合。

五板块：I 经典输入下终端归约保持；II/V 共享 Bessel 非消失链的 Capelli 代数及非零商抽取有实质纸面进展；TopG、III Row、IV VWin、V Theta/Green 仍未整体闭合。第211章反例传递隔离仍待完成。原每小时任务未修改。

实际验证：实时 HEAD、main.tex、台账、原章和上述 31 个固定源相关声明读取；审计分支 blob 回读、新节 14093 字符、8章不变、46 标签唯一、新引用目标及 LaTeX 环境配对通过字符串检查。未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理及循环依赖审计或独立专家复核。封面历史 v0.120 保留。GRH 尚未由本中文稿独立证明。


## 统一合稿阶段42（v0.157）：最低权张量过滤、K2/K3 传递与全阶导数控制

基线 cdcff6389c75878832f5e2105d3aaa3b84901f53。第708章原位新增十项结果（含明确条件式定理），最终 blob c66e99555bd8bd389fd0c0a92d2f8e78253735c5；章节提交 b83e6630be2a16f92d9832c3c267861b20075f84、e6afe6c12ac234ea29f3bdd2432cff615d4fb9d9。保持708章及 main.tex 不变。

| 本轮实际读取固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 的 28 个文件（相关声明） | blob |
|---|---|
| LowestKTypeLink.lean | 357c13c38d2adafd316c8d22fca88a79605e7b49 |
| LowestKTypeVectorExists.lean | fd7621c63e5da9583ab313d44b62efcc6fbe2045 |
| SACommSES.lean | 4a514711b4840b33aecfcdf57c13cc3054a1bebd |
| RightHolPowerDetDiag.lean | cce5d772f8beace1dcb84f4cfaeab91079b29e6c |
| LowestWeightLiftLemmas.lean | 4d2dab13d3d00b1e519ab9f4f558a7168ac8d0fa |
| LiftHighestWeightVector.lean | 492b62722b0b57edfb0ca4165b2928013d414ec3 |
| PsiDatum.lean | f65fdaddb74a4637b89a03aecfcc66339532ca76 |
| TransferStatement.lean | 8a14e378cde3f3b6b35cb99b585e5b3116a0821f |
| MemEigenTensorSpaceIff.lean | c22d2c6e7b2b2416977c63618bbf1d5318ea4238 |
| IndicatorRholMem.lean | c05490f832faa819bbf451795122e4266ff5ed49 |
| PropsKfin.lean | ea114a998f08c045008d9d70b5f6cbe3dd1e142a |
| DecDeriv.lean | d3b43c3ab1eb431542fe6db58307196da109c772 |
| DecDerivA.lean | 0a15fbca8aec9ad7474560e004351581a0b004fb |
| Transfer.lean | 6d830c278073b2f0f03bafe5bedc3d401702e8c7 |
| StdGapOfGapLap.lean | 19795dc046823c6c30900bdeff1664eccff2d3e0 |
| TensorActionApplyDual.lean | 861323b5a082533ec75a9422a8394789c84e8745 |
| PartialSumRootEq.lean | 2c3fe4fc9b4ceeb3f624afdde881969fe55ea1b4 |
| DualLowestKTypeOfStandard.lean | 890dd026873d680f36891a3d10007351ae7e4d27 |
| ThreeAddLeGapBound.lean | e357d7f85aa276edcdfe383285094ba1f1b003a2 |
| SchmidCas.lean | b18d684575644592654c6083ec80572b71281bd2 |
| CasimirGapAtNoncompactWeight.lean | 99f000619d04c193f90e96dc1c84346ebd91ac58 |
| TensVdApply.lean | 98c021e7195bc3ec083a2214fd618a914fceac6f |
| TMapSpec.lean | 589ac938cf23990d74159ed18e602e9d24f821e8 |
| MemLpOfBound.lean | b68513cfc37293e44062d2f59441ab9d67141376 |
| IntOfBound.lean | 95d6dab2618c59e49ab89d9832240f414ec89b73 |
| DecRepro.lean | 432a8b70a8f925a89d72cfe569a41df4ae151540 |
| TmETmapSmooth.lean | 2b28d8f963f8c828d18fffc81ba4520eef5eb1fb |
| PsiDatumStatement.lean | 4b86b3e665008ec78ff2575e82a176a3297ab5ac |

thm:verma-tensor-cone-708：经典 PBW、下 Borel 标准尾旗标/对偶前缀旗标、诱导正合及张量恒等式的次数三角证明，得到逐层最低权 Verma 模 M(ν±e_s)；Casimir 值精确给互异 Euler 根，Lagrange 投影过滤正合，每个特征层仅一非零商，源任意最低权生成商中权锥与顶点重数至多一成立。prop:phiP-lowest-module-708：实际 PhiP 为 PhiM∘inv，右微分转为 −L，开集内全纯、下根消失、对角权 μ，生成模块 MMT 对应上述定理。thm:lowest-type-trace-transfer-708：真实自由词空间的紧作用为 Ad 词、V、末坐标三因子；稳定核子空间逐紧平移，撤销末坐标矩阵，真实紧共轭积分逐阶微分并反演，Schur 秩一投影给逐点零，最后闭群生成空间的正交性证明 T_0(J_0)=0；保留 PsiMLocal 和真实最低型系数识别。thm:k2-weightcone-708：自由词 Euler 插入由迹逆张量共轭不变，T_0/Θ 交织，Θ 对角权偏移 Λ−ν；有限词层正交提升，q_s(𝓔) 后紧负根词结合最低权正锥及迹核传递，得 K2V 权锥与最高型线至多一；签名反转、复共轭群变换和带符号反转坐标恢复 K2Vd。真实表示识别仍须 PsiDatum/RigidUniversal/PsiMLocal；不再将 VermaCone 或紧型迹代数传递当独立假设。

prop:shifted-weight-gap-708：前缀和 γ=η−Λ 属[0,1]且整数，逐坐标∈{−1,0,1}，同号相邻根半和差及紧支配性给严格次序，异号间隙损失至多2，HC 格点、h−2>npq+1,n。thm:k3-minimal-descent-708：目标投影由原紧型 V^n 生成，非零像的初始紧型给固定前缀上界；以非负整数正根高度选最小，W_m 非零像将高度降 b−a，矛盾，Schmid 标量比较加根锥刚性确定目标最低型；仍保留 Wm_khw 和 schmid_casimir 的实质一阶 Bochner 及模型比较。prop:schmid-first-exclusion-708：实际正交分解和提升条件下，m(W_m)=0 迫使降低型提升在 W_p，异号半根计数差≥(4−n)/2，交叉 Casimir 上界 −2h'−2 与下界 2(h'−n+1) 矛盾。保留 lift_layer、ncV_one_decomp、Wp_bound、crossOp_khw 和 CFCore。prop:kfinite-closure-708：固定最高型有限层假设给等型空间有限维闭，紧群字符投影及稠密性传递每个等型分量，得闭包 K-finite 等于代数生成模；真实 Bochner 增量下界给层数 ceil_+((casValK η−casValK Λ)/(2(h−n+1)))，分层估计本身尚待证明。

thm:decderiv-compact-repro-708：真实最低型等型重数一和压缩系数下，光滑紧支撑近似恒等核在 V 上一致近似，等型投影与 K 共轭平均给标量 c、|c−1|≤1/2，归一化得到精确再生核；右方向微分经左 Haar 换元搬到紧核，逐词保持支撑与衰减，C_D=CR^a||β_D||_1；实际 a=h/(8√(2q0))、C=e^a n^(a/2)，常数不宣称跨权族统一。thm:tmap-period-derivative-708：真实 cJ/cJd 标准与对偶坐标微分精确符号、生成向量系数逐词、固定平移、Frobenius 逆范数相等，得到所有导数 1−a 幂；2(a−1)>2nq0 保证 L²，a−1>d_r 保证轨道支配微分，StepGap 实际阈值蕴含二者，故周期零核 Lie 稳定。保留实际表示识别、最低型重数一及光滑域供给，非无条件 StepUp/StepDown。

下一阶段直接核查 BochnerInequality/NcVOneDecomp.lean 的 Wm_khw、Wp_bound、crossOp_khw，Bochner 分层 k_highest_weight_layer_decomp、CFCore.casimir_eq_casVal_of_model、RigidUniversal 与 PsiFor/PsiMLocal。实际 evalP/evalM 框架字符、sigZero、BesselAll 尚待闭合。不重复本轮 PBW、根锥、紧核微分、参数路径及 Capelli。五板块：I 经典输入下终端归约保持；II/V 共享局部非消失链的权锥、最低权下降、全阶导数机制有实质进展；TopG、III Row、IV VWin、V Theta/Green 未整体闭合。第211章反例传递隔离待完成。原每小时任务未修改。

实际验证：实时 HEAD、main.tex、台账、原章及上述 28 个固定源相关声明读取；一次尝试读取猜测路径 TMapD.lean 得404，后通过实际 PsiDatumStatement、MemLpOfBound 确定定义；一次更新前 blob 比较手录错误，重读后按真实 SHA 校验提交。审计分支 blob 回读、新节 14744 字符、8章不变、57 标签唯一、新引用目标及 LaTeX 环境配对通过字符串检查；未执行 XeLaTeX、全书编译、Lean 内核重放、全局公理及循环依赖审计或独立专家复核。封面历史 v0.120 保留。GRH 尚未由本中文稿独立证明。


## v0.158 — Bochner 全层、Schmid、离散系列刚性和真实模型供给

基线 main a41452c8a2e14eb7184db159dc5b093978b59106；原第708章续写，不增章。固定 Lean 源 CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。新节 sec:bochner-rigidity-708，正文 blob e261a0672f1c483d325c50a78379b58c8eace9c0，四个连续正文提交 4958a61fc33e67a5783148e4c02404d4b32d1ef9、73406cace159abd1c632b3c83af853e8b3bf57bc、ca39fb8a9c0989fd47c7c28b307a9173a53ad267、7a2693d69aa2791cd9af3e33dc2caf7030b49755。

十二项新增结果：
- lem:bochner-tensor-weights-708：非紧张量最高权由最大非零坐标导出原最高权加 j 个非紧根。
- thm:bochner-cross-spectrum-708：交叉算子自伴且紧等变，紧 Casimir 张量展开给谱分支，负谱不高于 −h−1，正谱不低于 h−n+1；负谱最高权严格降低。
- lem:schmid-casimir-energy-708：从矩阵单位交换及伴随得到全 Casimir 能量恒等式，排除真实标量下的一阶降低紧型。
- prop:schmid-equivalence-708：Schmid 零映射等价于一阶层无降低紧型，不用预设全层结论。
- thm:bochner-layer-full-708：相邻非紧词交换模低层不变，逐位置负谱落入映射核；取正交原像，逐切片应用正谱界，加上紧因子非负 Casimir 得 cK(η)−cK(Λ)≥2j(h−n+1)。
- cor:bochner-admissibility-708：有限层截断、最低等型重数一及层上紧 Casimir 算子界，Vogan 最小性。
- thm:cfcore-model-comparison-708：双模紧同构图，在不预设第一模标量时，Schmid 等价与全层界逼出相同最高权线及相同 Casimir 标量。
- thm:analytic-closure-708：矩阵单位能量给任意固定方向迭代阶乘界；Taylor 余项、统一于起始层的小步半径、酉平移及极分解证明闭包群不变；以前轮有限重数机制识别闭包的紧有限向量。
- thm:rigid-graph-708：图与反图正交、最低等型重数一、系数 Gram 恒等得到刚性、唯一酉等价及不可约性。
- thm:psm-local-holo-708：紧群共轭积分全纯；三角主子式变换及紧群变系数分部积分中的 −4ρC 项，得到左右同号块微分式；实全维子空间恒等定理与极分解近邻路径给真实局部公式、双 K 等变和 Casimir 方程。
- thm:psifor-l2-model-708：由实际 Ψ 系数 L² 构造紧型；中心算子分布方程、K 共轭不变平滑近似、差向量统一能量界和闭生成元逐词极限供给光滑域；紧字符投影逐点识别压缩系数；经典平方可积不可约酉表示定理供给离散系列与形式度。此处不调用 DecDeriv、K2/K3 或目标非消失，避免循环。
- prop:hc-compact-weight-exists-708：真实 HC 格点推出 μ 整数和 Λ 整数支配权，按块有限维最高权分类供给 KType。

本节实际适用 GapLap 的大间隙（包括 K3 的 h−2 参数）。前文 thm:casimir-phi-decay-708、prop:casimir-operator-decay-708 已给 Ψ 自身衰减；以 thm:unitary-vol-growth-708 的较粗体积指数 2nq0 得 a>nq0 时的 L²。本节不宣称恢复源 IsPsiFor 在单独 h>8nq0 下的全部较锐利积分结论。经典输入明确保留：有限维紧群最高权分类、PBW、光滑向量公共迭代生成元域判别、平方可积不可约表示定理与 Schur 正交；使用同一 Haar 归一化。

实际读取固定源码 39 个相关文件（以下路径以 src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/ 为根，列 blob 便于复核）：
| 文件 | blob |
|---|---|
| BochnerInequality/NcVOneDecomp.lean | cdca52cda9f9d6fff6faf4d40a360cc3e1e8899c |
| DiscreteSeriesExistence/CFCore.lean | eb85e792957a44c2e284fa2aaacea2a9f7a764ea |
| BochnerInequality/CasimirGapAtNoncompactWeight.lean | 99f000619d04c193f90e96dc1c84346ebd91ac58 |
| BochnerInequality/CrossOpEigGap.lean | cfcca063c8307d3026584747ef70c9ac8f1c0143 |
| BochnerInequality/LayerBound.lean | b78b00fc8e3b200b528f22a05133b6636196ad8a |
| BochnerInequality/SchForm.lean | 7624ed78f629d2af66cf71d64f4866be119d0f4a |
| BochnerInequality/Numerics.lean | ed1eebbd607e4ad9d38bcf22f5d53ab9d25a757f |
| BochnerInequality/BochIneq.lean | 3055a9e34e1a524e51cd3b9e69d1431331c4bf3c |
| BochnerInequality/SchPhiOneApply.lean | 1fa9a3a11619b2684464d6d6d88c2d4eb1a8a74c |
| BochnerInequality/InnerCrossOpEigEqZero.lean | 8d4f1fb410c208bcf10eac9ff18cf01b40023e5c |
| BochnerInequality/LayerWeight.lean | 58f8b37d1ef4b6873833c45e47c22c6c460f37f1 |
| CasimirAlgebra/KhwLowKSubRootEqZero.lean | bc0479f07d6de9a1db05be6b897646c0cf520abc |
| BochnerInequality/Weights.lean | ebc5c2660b5f5a2eafe5525151bbc4deeda4426f |
| BochnerInequality/BigCas.lean | 7305b3fa3816587396d01abf3afcd9176f70e36c |
| RigidityTheorems/RigidUniversal.lean | 66d5c1d5f52e6e9c5fa29858c711c16d1fa32511 |
| AnalyticVectors/Closure.lean | fb0ec90ebf4bea23825c4ef7386a1411c6b7d3a1 |
| BochnerInequality/NumRho.lean | 56bac33a2cb8b2267a20f1e3777ca5e7ccaa1b2a |
| DiscreteSeriesExistence/CFCoreA.lean | d20514de13987e28ebe7869453a20ba9fd905471 |
| DiscreteSeriesExistence/CFCoreB.lean | 53a3974466fd01002ca7a6e9f8db424f0236a7c2 |
| RigidityTheorems/RigidOrth.lean | 8b3ce39316a30d4f369d1142e6b7798f39f491d5 |
| CasimirCoefficients/PsiFor.lean | 1fbb929d7a2cd53fe888b11362fb708781ae6db0 |
| CasimirCoefficients/PsiMLocal.lean | 2729addf517c732e9e0e3858705a479bde26fcd9 |
| CasimirCoefficients/PsMInfNhd.lean | 31e30455eaa40a5b657b9378f4d66b0d251f2147 |
| DiscreteSeriesExistence/DatumInj.lean | 0d53f30426e545a9f4a1c9d74bf29baa5fb01b20 |
| DiscreteSeriesExistence/FormulaF.lean | a32aa29a8e89d6265f4a6d9a3ac1eca180c1050d |
| CasimirCoefficients/LholClmEventually.lean | c7cce3fd94324b9ec419332efafd7a14f117461a |
| DiscreteSeriesExistence/EqZeroOfDatumEmbeddingEqZero.lean | 837514e497ed45412c343f5c12885ffa7c3ee6e5 |
| CasimirCoefficients/CasLPsM.lean | ac93dc5a05318f9a5dd2287808b321c389410ab6 |
| CasimirCoefficients/ToMKMulInv.lean | 8a17b9412ba9b9a6fb30740e71dcbb37fd668d68 |
| CasimirCoefficients/InfRight.lean | 1a54c727792074a97805d2cdc41612f30c99f837 |
| CasimirCoefficients/ContinuousConjProjection.lean | 57e1815d4b3b6b62ad5bc6bcc39c2760671ae005 |
| CasimirCoefficients/InfRightA.lean | f6ca50f2b2a312d4dbcda42789e475e715b7e295 |
| CasimirCoefficients/LowMinusUpExpand.lean | 605c0120f50c50b64b24e1a6a43abb85ac35cb2f |
| LaplaceOperators/EquivariantL2Space.lean | 0bc8d68142a1ae20b741566717c2f973dc1a0c2a |
| CasimirCoefficients/PhiCas.lean | e0c204e8e8808da2c8bd2bd1fe9d2f1e8b888c3c |
| CasimirCoefficients/Integr.lean | ed69c997aa4598668e94c4a93ad5f617594b865f |
| DiscreteSeriesExistence/RightDerivativeToL2.lean | b8ff07aa374f5ef14f9ab920616778f9a4f23b87 |
| HighestWeights/Exists.lean | 25a79d93c8545bc4ea6b03aa2c9dd9ec05f4bb73 |
| CasimirCoefficients/ExistsMu.lean | 2a7f87f2ea37aa167fca417ded3b33c055d77b3d |

依赖边界：K2/K3、DecDeriv、周期微分此前保留的上述真实离散系列模型与 Bochner 输入已在大间隙适用范围给出纸面证明，不代表全部 StepUp/StepDown 接口核对完毕。下一轮直接核查 evalP/evalM 实际框架根字符、eig/quot 同映射与 finStep 非零周期传递、sigZero、BesselAll；不重复本轮全层及模型证明。五板块：I 经典输入下终端归约保持；II/V 共享局部非消失链实质推进；II TopG、III Row/Galois、IV VWin/Selmer、V Theta/Green 尚未整体闭合。第211章反例传递隔离仍待处理。原每小时任务未修改。

实际质检：基线 HEAD、原台账、main.tex、原章、固定源相关声明读取；正文新节回读 16344 字符，12 项定理/引理/命题/推论，新增章节内标签13个（含节），全文该章文件70个唯一标签，8章不变，新增引用均有目标，环境配对通过字符串检查；未实际执行 XeLaTeX、全书编译、Lean 内核重放、全局公理/循环依赖审计及独立专家复核。封面仍保留历史 v0.120。不得据此宣布 GRH 中文独立证明完成。

## v0.159 — 真实框架、升降步与 BesselNVG 终端算子非零

基线 main b16cce24cb4af7a87a7ace0e137a37f7169600d6；第708章原位续写。固定 Lean 源 CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。正文提交 6f03e7d98f3d5d127751c1588e3f35a61924728c、d320d92f123d2cc361aa0c59d5cb4027691a316c、442f38720e64bee6f24fafb440e1b9c796e1f178；正文 blob 820426ec36110f2b7a01707542d935545a7f488c。

新增九项结果：
- prop:frame-character-real-708：固定双曲框架、实 Lie 方向复化、真实字符简单根的非零性与其余根消失、紧块微分交织。r=0 无简单根因子。
- thm:eval-up-down-real-708：标准/对偶分别用实际 Q 的末行与逆矩阵列，Capelli 删除末行和指定列；r>0 精确符号 (-1)^k，r=0 紧主子式。非共振因子 u_j−λ_s∓1/2；同一非零周期向量进入正确 Euler 特征空间。
- prop:quot-same-period-708：固定全部 Bessel 数据及 ξ，连续代表由 Haar 满支撑识别，周期零核饱和；用 K2/K3 与闭生成空间机制取最低紧型上的线性补。
- thm:finstep-real-708：同一 Haar 下形式度归一化，Schur 卷积逐点复现，三重域积分由 δ=a−1>4max(b_G,b_S) 支配；Fubini 将原非零周期传入目标参数 BesselNZ。
- thm:bessel-data-transport-real-708：Witt 中间块等距、双曲对角缩放、字符匹配、Haar 正比例的逆数、Cayley 改换、双紧等变和不可约紧轨道张成；由存在见证传至任意实际数据、任意非零最低型向量。
- prop:sigzero-model-real-708：由 v0.158 的真实 Ψ 模型供给源大间隙离散系列及最低型系数、形式度和衰减，不调用目标非消失。
- prop:arbitrary-ds-coefficient-708：K 平均光滑近似单位产生光滑最低紧型；Vogan 最小条件排除一阶降低型，CFCore 模型比较得到 Casimir 标量；闭包、重数一和刚性给任意实际 IsDS 的最低向量系数识别。
- prop:bessel-gapbig-exact-708：有限相邻差最小值给真实 h，源 hNeed 三项以 160q²n² 控制，严格小于 GapBig 下界。
- thm:bessel-operator-nv-708：由目标参数非零传递和上述运输取得向量非零；算子范数绝对可积，连续线性求值与 Bochner 积分交换，给真实 BesselNVG 算子非零（并非商空间再生向量）。

源文件核查表（固定 commit；路径相对于 src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/；LE=LaplaceOperators/LaplaceEstimates，BV=LaplaceOperators/BesselVectors，SG=LaplaceOperators/SpectralGap，DSE=DiscreteSeriesExistence）：
| 文件 | blob |
|---|---|
| LE/CapIdx.lean | 308c30a631aaef4db01c99429fdee7c492d9f28a |
| LE/SumGammaNnMinus.lean | 61b4a13665df1823e245d3cb5ada3d6d16387d5c |
| LE/ToL2EqZeroOfEqZeroOnUJset.lean | f602c8bb267e31ec9510e7126d0998478b725f8c |
| DSE/SigZeroTop.lean | 7ff602fb25d6cd389ef7c79d799d71b525492e7d |
| LE/HaarRightStatement.lean | 1e1778bc117a4b0e9950ef5dcac009eaefd4380b |
| LE/FinFub.lean | 8c93a6d81e726940d78779212f475b56272da50d |
| LE/FinProj.lean | b424058920ba576d5809d8f993f6653362be7012 |
| LaplaceOperators/Transport.lean | 490464f1d9b2d15275bcfe9755f5de7654a948ea |
| LaplaceOperators/ParitySignEqGapSign.lean | 797d9569d176062c086d3e437e10a5022e5b86f7 |
| LE/LFSingleNe.lean | 3866de8131bc0dc8667fa74826871627aee5d2fa |
| LE/BlockEmbeddingSkewHermitian.lean | 51087b788a2dbe861f04b1a328db47a82af720f8 |
| LE/ProductBoundThreeFactors.lean | e28a04e85b79dd0a5419cd0d2952e9b4630ac25f |
| LE/ListProdMemOfForall.lean | c32587483b61e929e02e2f524505919649061c23 |
| LE/EvalPB.lean | b28511459efc766eeffcb037ef1b7afbbe920766 |
| LE/QuotP.lean | a07ee813e91eb1c4c2efd71e0c1dd15ff75e4ae6 |
| LE/QuotM.lean | 7bfa9093858959c95719eeb9563cde93bddf76c3 |
| LE/StepUp.lean | cd8b418105918863176f05bbe2ebf2e5da99ee35 |
| LE/StepDown.lean | 80b6b9fc387b66b213036b9a770a19d194de3b86 |
| LE/ReproducingFormulaClosedInvariant.lean | 129303563bcfadb22521b567bfce749cdeba6348 |
| LE/SIntEquiv.lean | e5d0ae70fe681e026dfb17312217e87930dcf7c1 |
| LE/FinBFrobConjGe.lean | 24820fd5317ac3a311aed58c061ba7c255d0f4a5 |
| LE/ImageLeClosGen.lean | 16a168262a4f8e792ed5b7cdeda95333c88eb18d |
| BV/BesselNVGOfNv.lean | 89c9ab6ffaac8c4b40f8fbb8dd1f2b9ed2482bc5 |
| LaplaceOperators/TransportGeo.lean | 43b18a8bcef374e52941867ef1f67db6c9ea3126 |
| BV/BesselNV.lean | e475e7c95a51a23f17e4e63391135015535b6014 |
| SG/GapBigLap.lean | 39f7fb2ae2fa88a3ac3ea8efd2058fa3a259955a |
| BV/ClmInt.lean | 865f26224499ef4d9cac3b62e2f3cf4672c78d67 |
| BV/IsClosedUWset.lean | 663f21460e5dd1b4405de106041e9fd1e377daa3 |
| SG/DSUniv.lean | 29467b9a35b0d22dea202d43b2aec475522c0b6f |
| SG/GapNum.lean | 4cbfa2eb86e895f6dd3261c47080aea2365831e6 |
| DSE/EquivSigLamOfIsDS.lean | 7779cb31abae4697cde2831b1ae43c24bd95956e |
| DSE/Arbitrary.lean | 96e3fca5e07dd25ae6812c97aab7dca820e7f6e3 |
| DSE/VNormSqLowKSubRootLt.lean | 97d43c0981c4a5171e0cd2b28d9ce4caf4d4da44 |
| DSE/CFPrime.lean | d8b74798732cd652aa2e8c3b7bfaf7504ddc91ce |

闭合边界：在前文 StepIBase/允许参数路径及明确经典输入下，局部 BesselNVG 子链已有初始非零→升降步→目标参数→任意实际数据与最低型→算子非零的纸面接合；不是已经完成独立形式化验证。下一轮核对 TopClosed 到 BesselNVGap 的类型桥，优先 WlocExists、FoldOK 的实际局部商测度、L²、再生及唯一性接口，不重复 Bochner、Capelli 或本轮局部周期。五板块：I 经典输入下终端归约保持；II/V 局部非消失子链推进；II TopG、III Row/Galois、IV VWin/Selmer、V Theta/Green 尚未整体闭合；第211章反例隔离未完成。原每小时任务未修改。

质检：实际读取实时基线、main.tex、台账、原章和上述34个固定源文件；正文回读，新增9个数学结果及1节标签，文件80个唯一标签，8章结构不变，新引用目标存在、LaTeX 环境配对通过字符串检查；纠正第一次提交中的 r>0 Capelli 符号为 (-1)^k。未执行 XeLaTeX、整书编译、Lean 内核重放、全局公理/循环依赖审计及独立专家复核。经典 Witt 延拓、紧最高权分类、PBW、光滑卷积、平方可积表示 Schur 正交、Haar 理论仍为明确输入。封面历史版本不改。不得据此宣布 GRH 独立证明完成。

## v0.160 — 局部 Bessel 商积分、再生、重数一与秩一周期闭合（2026-11-25）

基线 main: `55cb3ffde6e909e345f6f021df5d59cf94247429`。正文仍为 `chapters/701_708_integral_approximation_local_wu_decay.tex`，原8章结构及全书708章不变。正文两次提交 `fd715e1be0b540a7c407482a942dcb421be3f339`、`6f22c528c44225f9888809a8d302d6db1787d9ec`，最终正文 blob `d4fd6c28ae86bc2f5a216f518c6473f9a1df76da`。

新增10个数学结果（3节）：
- wloc-haar-weil：真实半直积幺模性、乘积 Haar 正有限比例、非负 Weil 展开及商测度集中性。
- wloc-pointwise-majorant：固定平移最低型系数的带权 L1，幺幂轨道积分多项式上界，紧集一致支配与 Bessel 等变波包。
- wloc-quotient-norm：带权商 L1、通过 F² 展开得到 L2 有限性；点态非零经 Weil 与开集正 Haar 推出商 L2 严格正，不由 L1 直接推 L2。
- wloc-compact-reprod：紧群共轭平均近似恒等，经最低型标量归一化，给实际大间隙分支紧支撑再生。
- wloc-exists-real：BesselNVGap 到实际归一化 Wloc，形式度核与紧支撑核的逐点 Fubini 再生，保持同一数据。
- quotient-right-hilbert：局部截面证明推前商测度右不变、Hilbert 截面与强连续右平移，局部 L2 估计。
- bessel-ofw-direct：Schur 卷积投影、Gram 恒等构造等距倍数交织，局部 Sobolev 给光滑代表与有限 Lie 词半范数；无需预先假设重数一。
- bessel-jsz-applicability：逐项对照实际旗标 S、N、U(k)、复字符的 generic 条件、完备离散系列的光滑 globalization、有限维对偶及连续 Hom，适用 Jiang–Sun–Zhu Theorem A。
- bessel-rank-one-dd：群循环有限线性张成域上由唯一性、伴随及 Weil–Schur 恒等式得到非负秩一周期和准确形式度比例；全零分支单独处理。不得从该代数域直接推出任意光滑向量的 AtForm/AtFormAdm。
- loc-w-decay-transfer：实际同一数据的 W 与 W0 比例非零，继承再生及带权 L1，坐标变换沿用前文测度比例。

明确经典输入：D. Jiang, B. Sun, C.-B. Zhu, *Uniqueness of Bessel Models: The Archimedean Case*, GAFA 20 (2010), 690–709, DOI 10.1007/s00039-010-0077-4，arXiv:0908.1728v2, Theorem A, §§2.1–2.2。核对原文定理、旗标与 generic character 定义；不声称重新证明该经典定理。另使用 Harish-Chandra admissibility、Casselman–Wallach 光滑 globalization、局部 Sobolev、Haar/Weil、Schur 正交。只覆盖实际完备 Hilbert 与有限维紧型，源 UniqGap 较宽类型量词尚未全部覆盖。

固定 Lean 源 `CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`。读取下列28个相关文件与声明。缩写 UHP=src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts，LWC=UHP/LocalWeightCharts，SLT=src/Formalism/LocalToGlobal/SiegelLatticeTheory，BM=src/CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels。

| 固定源路径 | blob |
|---|---|
| LWC/L2SGWfEqOne.lean | 5d3a88183adf98b85ed88cf123fa6aa9321e66d0 |
| LWC/WavePacketL1L2OfNilpotentChart.lean | be5df7a67da0ab8ed70bad1bb7bc46a3a059fd64 |
| LWC/NChartP.lean | 69c7f02a87c13d89be37400cb69655a62896361c |
| UHP/HCReprodM.lean | 42eb9db4603332425f773e6e31d08f5e7430daf7 |
| LWC/WavePacketL1L2OfHypotheses.lean | 54c2610a4d1a2bf3e71c2614dd5476a4edb30981 |
| LWC/ANonzeroOf.lean | c7a059d5948dd40d6e6afad0b0d87b8cec37c310 |
| LWC/AKindR.lean | 56cfd36762989b6e1976d2cedb525b4d81948e89 |
| LWC/DecayR.lean | a1633c1d7205b40e79a608f0eec3061b2a9ffe9a |
| LWC/ProductDecompositionHolds.lean | d010d6eb7595e952b27cf310545a5ac7d8579f6a |
| LWC/StarOfInv.lean | 30dd1aae6f71dd5eee91bca607df6fce85235092 |
| LWC/Unfold.lean | 26483578f51710d5d6cc1674fdd082c2f242e666 |
| LWC/WavePacketL1L2.lean | 33b0d65d97532f5b954541133a3cdd9fd63a1aac |
| UHP/SettingBlocks.lean | ff54210e9b0112d1adc89da920cf80c019f7ee31 |
| UHP/InHHCut.lean | 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0 |
| UHP/InHHAlg.lean | a0818d20735e89ef490514da89a899443b6e90f1 |
| SLT/WeightedGaugeFactors/FactsDS.lean | 72a5de45aaa94f5237f4d85a7eb9ea57df073ab9 |
| SLT/FlagStabilizerTensors/RootLatticeThresholds/LocUniqGen.lean | dc3ba297ed432ae5e3ecc9bd5733be712ce60364 |
| SLT/FlagStabilizerTensors/LocWSOf.lean | bdd96cd6896afa9333c1ffa1cfaf6d43f0804b6d |
| SLT/HaarTransversals/WuDecay.lean | 334cf439a37c7bcbd70086a204267b822311f603 |
| BM/DoubleCosetBesselBoundOfGap.lean | 06ea4af68d037805111502dd28b2fd4ee9b2c7af |
| BM/DoubleCosetBesselBoundOfGapConstantLe.lean | 704ac921d699144d47d94f81d4dc5891449fda9c |
| BM/LocalUniquenessReduction.lean | c9503f25d86343b890c80731e7aa054959b7c46e |
| BM/AtFormAdmOneOfSteps.lean | 21c10c7d4375e1829def8bc3942e9c15ac033a17 |
| src/CompanionTheory/AutomorphicTheory/BesselOrbitBounds/BesselMapUniqueness/BesselMapUniqGap.lean | b66140921174285c788e053d71cfa3378bfdcd1e |
| src/Formalism/PeriodIntegrals/BesselMapUniq.lean | caf828403012c54cab50dd52bf1460b24ccd8b6f |
| src/Formalism/PeriodIntegrals/QuotSetU.lean | 497009981ba5924f987231836af4490f439fc7fb |
| src/Formalism/HermitianCurvature/BesselNonvanishingReduction.lean | 380fc621afcf4dee6851794acfd80d1203957dc6 |
| src/Formalism/FormalDegreeBessel/StatementG.lean | f2de1761fa17d24c1f50244e1da660c3193d1dfd |

闭合边界：局部 WlocExists、BesselOfW、LocUniq 核心及 DDForm 循环域在上述经典输入与前文条件下完成纸面接合；不是独立形式化验证。FactsDS 的 BesselNVGap 直接接 TopClosed.besselNVG。实际商测度仍由给定 Weil 数据供给，不能凭本轮证明宣称全局数据已构造。下一轮优先同一 HidaSetting 上的有限无穷处乘积、QuotProdK/NUnimodLoc/LocScalarStep 到 WuDecay，随后 FoldOK：逐项 KsetSplit、UnipotentConjugateInLevel、RatLevi、PsiProd、SratFund、MultPoly、IUnfold、FoldReadyX。InHHAlg.phReprod_of 使用 Ωi×C、a/μf(C)（有限层紧邻域正有限 Haar），保持右角色模1；不得省略 multiplicity integral 或普遍 Ω/Fs 量词。AtForm/AtFormAdm 全域需统一导数带权积分；第211章反例隔离仍待完成。

五板块：I 经典输入下终端归约保持；II TopG 的局部 Bessel 分支实质推进但全局未闭；III Row/Galois 未闭；IV VWin/Selmer/高度界部分闭；V Theta/Green 的局部周期、衰减与形式度接口进一步接合但全局未闭。原每小时任务未修改。

质检：正文回读与字符串级 LaTeX 环境匹配、93个标签唯一性、新引用目标检查，8章结构不变；本轮正文净增17931个 JavaScript 字符（含换行）。未执行 XeLaTeX 编译、Lean 内核重放、全局公理/循环依赖审计与独立专家复核。不得据此宣布 GRH 独立证明完成。

## v0.161 — 有限无穷位商测度及 IUnfold 乘重积分桥（2026-11-25）

实时基线 main `b407526c57bf9904ca827828f81b4a9a7d707027`。原第708章内补入6项数学结果，不新增文件、不增章。正文提交 [fcacdac](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fcacdacd501a3a00d60db3939d3e59f9ba7300d9)，回读 blob `2dcc1607f7a2e388df2fe47a9570c5c2d2b7fa28`，原文件8章、100个唯一标签，新引用目标均存在，新增环境配对静态检查通过。

- wu-finite-quotient：由真实闭半直积、紧群保幺幂 Haar、局部商 Weil 及 Borel 截面归一化密度，证明 QuotRaw.quotRaw 所需正有限比例 C=(c_N c_H)^{-1} 与乘积商积分。环境测度不误称右不变；保留实际闭子群及 Haar 识别。
- wu-product-height-meas：实际全积旗标下高度下确界等于局部下确界乘积，至少1、有限、上半连续、商不变；无需可测最小化者。
- wu-tensor-gram：由 tensU_inner、tensU_span 直接推出多线性及满等距张量识别，排除零空间分支，补第706–707章。
- wu-section-cut：Borel 截面纤维坐标给 a∈[0,1]、B=η((D∩S)∪{1})<∞ 及所有 c∈D∩S 的共同 t；接 SinfSection。
- wu-mult-poly：有限覆盖、乘重右平移/左Γ不变、紧集 τ 正最小值及 4n²f 指数运输；LatCount、DistTri、ReductionTau、TauTrans、NormPow、OmCover 的实际供给仍保留。
- wu-iunfold-majorant：区分接近高度下确界的 t 与截面选择 t'；使用紧开有限位投影、实际列界、同一稳定子覆盖及非负 Weil/Tonelli，得乘重积分 ≤ K μ_f(C_f) B∫w dν_Q。覆盖全部紧 Ω、全部基本域 Fs；不等同完整 FoldOK 的统一 Ω₀、a 及 IsFoldDatum 再生。

实际固定源 7cbf7a0（路径相对于 src/Formalism/LocalToGlobal/SiegelLatticeTheory）：
| 文件 | blob |
|---|---|
| HaarTransversals/WuDecay.lean | 334cf439a37c7bcbd70086a204267b822311f603 |
| HaarTransversals/UnitaryHaarProducts/QuotRaw.lean | 463ca7578e1f408ddc40a9efffdfacf993aa04a0 |
| HaarTransversals/UnitaryHaarProducts/BesselLevi.lean | 8b785706dc19f51ca31de8aad50f3a8cf1a402e4 |
| HaarTransversals/UnitaryHaarProducts/SCompact.lean | def618593bd86f09006c268414caca520779a82a |
| HaarTransversals/UnitaryHaarProducts/IUnfold.lean | 20deb3e16218dce2763358c37fd9e8bde3258d8c |
| HaarTransversals/UnitaryHaarProducts/HaarOn.lean | 94e2ecff67bb6e9ac330225d8834fa3800ad2116 |
| HaarTransversals/UnitaryHaarProducts/SettingBlocks.lean | ff54210e9b0112d1adc89da920cf80c019f7ee31 |
| HaarTransversals/UnitaryHaarProducts/InHHAlg.lean | a0818d20735e89ef490514da89a899443b6e90f1 |
| FlagStabilizerTensors/RootLatticeThresholds/LocUniqGen.lean | dc3ba297ed432ae5e3ecc9bd5733be712ce60364 |
| FlagStabilizerTensors/LocWSOf.lean | bdd96cd6896afa9333c1ffa1cfaf6d43f0804b6d |

五板块仍按真实 Dirichlet GRH 终端 H 审计：I 经典输入下终端归约保持；II 局部到全局分析链新增纸面接合、算术供给及完整 FoldOK 待证；III Row/Galois 未闭；IV VWin/Selmer/统一高度未闭；V Theta/Green 真实全局匹配及体积界未闭。第211章反例隔离待证。未进行 Lean 重放或独立同行复核。现有 GitHub Actions grh-closure-tex.yml 的 push 路径包含正文及本台账，实际配置为构建 main、closure-main 并上传 PDF/log artifact，不自动提交 PDF 至分支；本次未确认编译成功或二进制产物推送。原每小时任务不修改。

## v0.162 — 统一再生核、基本域、Poincaré 级数及双陪集内积（2026-11-25）

实时基线 `fb7592a1bd901f834c4f7b29221c53957636e275`。不新增文件或编号章；在原第708章追加6项数学结果，正文提交 [42ba13f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/42ba13feba41a39237faccd5acfa1083089a8785)，回读 blob `d3532991cfb2502b7b2d3473c89dbff32c348c33`。新增8991个 JavaScript 字符；文件8章、107个唯一标签，新增引用均存在、环境配对静态检查通过。

- fold-discrete-domain：在二可数局部紧 Hausdorff 群与离散有理子群输入下构造 Borel 基本域，精确不交覆盖及积分公式，接 SratFund。指定 X.B.fund 的 FundBridge 尚待实际识别。
- fold-uniform-reprod：固定实际 WuReprod，连续列与绝对 Bochner 积分交换；右 K2 酉角色保持范数，选正有限 Haar 的紧邻域 C，统一 Ω₀=Ωi×C、a₀=a/μf(C)，独立于全部 T,y。较大 Ω 由单调性；Ph 的连续性含无分解零分支。
- fold-level-character：KsetSplit、UnipotentConjugateInLevel、真实 NfinGroup/NfinConj 输入下闭合 LevelDec、PhWellDef 的精确角色相消；未构造两个算术前件。
- fold-rational-left：RatLevi、PsiProd 及列等变性条件下证明 PhLeftInv，包括零分支；保留真实有理矩阵分解及加法角色全局归一。
- fold-poincare-l2：真实 mΩ(x) 的有限性与 Borel 可测性（紧投影及可数并）；精确折叠界 Pabs(x)≤a mΩ(x)Q；任意基本域的 L² 界 ∫Pabs²≤aQI≤aI²，证明绝对收敛、代表无关、可测与 Γ 不变。
- fold-poincare-inner：非负先展开，∫_{FΓ}Pabs P'abs≤aQI'；双陪集 S\Γ/S' 的 J_r=r⁻¹Sr∩S' 与 S_r=rJ_rr⁻¹ 方向、绝对积分总和及复内积恒等式。接 PoincareSeriesInner，不省略乘重积分前件。

实际读取固定源 7cbf7a0，以下路径相对于 src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals：
| 文件 | blob |
|---|---|
| UnitaryHaarProducts/InHHAlg.lean | a0818d20735e89ef490514da89a899443b6e90f1 |
| UnitaryHaarProducts/InHHCut.lean | 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0 |
| UnitaryHaarProducts/SCompact.lean | def618593bd86f09006c268414caca520779a82a |
| WuDecay.lean | 334cf439a37c7bcbd70086a204267b822311f603 |
| PoincareInHH.lean | 7bf59cba2a1bbcb1c81a5182c4155de354f9def4 |
| FoldBound.lean | e3d137671dd7e7c58e32eec50b2b37745c36afc2 |
| PoincareSeriesSquareIntegrable.lean | d81b48d3d01931080e03e226f044802999df3d96 |

五板块：I 经典终端归约保持；II/V 折叠、绝对收敛、L²、内积接口条件式接合；III Row/Galois、IV VWin/Selmer 尚未闭合。下一轮优先实际 KsetSplit、UnipotentConjugateInLevel、RatLevi、PsiProd、SCompact、LatCount/TauTrans 及 FoldReadyX 的供给，再核对 FundBridge 与 Rph/Re 作为 L² 卷积算子的识别。禁止将六项桥梁定理视作全链无条件闭合。第211章反例隔离、Lean 内核重放与独立复核仍待完成。不能由章节数或历史批次估计最终数学闭合日期。

构建边界：本地虽有 XeLaTeX/latexmk，但 git ls-remote 因 GitHub DNS 无法解析失败，未获得完整工程。现有 Actions 工作流按 push 构建并上传 PDF/log artifact；不自动提交 PDF 至分支。本轮不创建新 PDF 路径、不冒称编译成功。原每小时任务不修改。

## v0.163 — 实际旗标 Levi 分解、角色乘积与有限位整性（2026-11-25）

基线 `586665fec0687ce849044a31f6e52dff11bb9718`，原第708章新增6项结果、6775个字符，不新增文件、编号章。正文提交 [a3ae59d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a3ae59de9d778ccfc4a2d74936e4e2f6d8a6e998)，回读 blob `4366986c55c4dcf3ab7467dae02b959049f2078f`，8章、114个唯一标签，新增环境配对、引用检查通过。

- fold-rational-levi：真实双曲分解 U⊕M⊕Y，U⊥/U 上诱导 B，Bz=z；h_s=diag(1,B,1)，n=s h_s⁻¹。唯一、定义在 F 上，保留有限位基变换，不把非零 adele 当单位。接 RatLevi。
- fold-unipotent-roots：过滤降低、根坐标 C_a(nn')=C_a(n)+C_a(n')、H 共轭不变，接 NfinGroup/NfinConj。
- fold-psi-product：精确 c=g⁻¹∑h_E(f_a,A t_a)，两类坐标运输与 psiEf_rat 得 PsiProd；保留源复共轭之和，未由可加性单独推单位模。
- fold-kset-split：第704章格保持中间投影 p_M 在有限位实际识别下，从 nh 保格及逆推出 h,n 保格；无需自由格。
- fold-level-local-congruence：在局部配对整性及参考向量同余成立时，证明 K2cong 三条件、根和同余和 bw_dual 相邻项消失；全局 UnipotentConjugateInLevel 仍待核对远离水平素位整性及 InAt/mL 的真实识别。
- fold-scompact-assembly：实际 adele 点与拓扑识别条件下，正定实处酉群无分裂环面、无 F-有理字符，引用经典 Godement 紧性判据及幺幂商紧性，经 S=N⋊H 的两次有理分解构造紧覆盖。非独立重证约化理论。

固定上游 7cbf7a0，路径相对于 src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals：
| 文件 | blob |
|---|---|
| HidaSetting.lean | 7f21195438209fd7fc4d0b081fe53297f07fb9c4 |
| PoincareInHH.lean | 7bf59cba2a1bbcb1c81a5182c4155de354f9def4 |
| UnitaryHaarProducts/InHHAlg.lean | a0818d20735e89ef490514da89a899443b6e90f1 |
| UnitaryHaarProducts/ConcreteLevelAdelicSubset.lean | cb515ff8f9b9602e89b8225f2296457b4cef89ad |
| UnitaryHaarProducts/SettingBlocks.lean | ff54210e9b0112d1adc89da920cf80c019f7ee31 |

五板块仍为0/5整体无条件闭合；I 经典终端归约保持，II/V 算术供给的纸面接口推进，III Row/Galois、IV VWin/Selmer 保留独立义务。不能按新增引理数量外推日期。优先完成实际有限位角色差整性、拓扑识别及 LatCount/TauTrans，再核对 FoldOK、InHH、TopG 传递链。第211章反例隔离、Lean 内核重放及独立复核仍待完成。

构建：本轮实际检测 xelatex、latexmk 存在；git ls-remote 报 Could not resolve host: github.com，未取得完整工程，未编译 PDF。现有 grh-closure-tex.yml 配置保留，按 push 构建并上传 artifact，不自动提交二进制到分支；没有新增 PDF 路径，不宣称编译成功。原每小时任务未修改。

## v0.164 — 终端反向重构工作单（2026-11-25，现行优先级）

基线 `8daf950c571708b2d7ef5b9525ca1fb71660ea0f`。依用户最新要求，将原第548章既有顶层审计段落**原位替换**为反向切口，不新增章节、文件，不再延伸第708章的旁支。正文提交 [ef25eac](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ef25eac22c9845c2277cf0caf698fad2114077f9)，六项计数订正提交 [c258105](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c2581051abc9c127d526026528b29588e1e5e8ff)，最终 blob `e336c49a012b9d3cf2675b3df7623caa5770e330`。本文件历史版本保留；新工作单优先于旧的“下一轮”记录。62个唯一标签、原8章保持，新增环境与引用静态检查通过。

### 唯一终点与六个可审计交付物

H = allChi = EveryCharacter；量词覆盖全部正模数、字符、Re s>1/2，且排除主字符 s=1。五个 Main 声明中其余四个均由 H 经经典归约得到。I 的交付物是归约，不是独立证明 H。

| 板块 | 交付物/核验切口 | 复用既有材料 | 本轮状态 |
|---|---|---|---|
| I | H 到四终端及本原化 | 548、重建3–4；不重复证明经典定理 | 纸面归约完成 |
| II | TopG + 同一族尺度估计 + FormB/完整窗口 | 564、573–588 | 真实 TopG 与统一供给未闭 |
| III | R=Row0b(recT)，L=RecTExists | 549–556及相关几何/参数材料 | R、L 全部强化条件待审 |
| IV | W=VWin，逐 ψ 的 VWinAt ψ 401 | 541–556 | 计数及真实窗口供给未闭 |
| V | G=Green，D=Nonempty HypsAlt（closed LinkN、DefiniteSideCondition） | 既有 Theta/几何/体积章节 | 真实全局匹配、共同见证未闭 |

源码链：R 与 L 给 OpenLiteratureStatements O；R 给 W；O 的前六项供给经 SiegelEisensteinSecondTermHypotheses 给 G,D；G,D 给 TopG；W 给每 ψ 的 HostExW(3/2,GChi ψ.req)；TopG、HostExW、同一族的尺度上界及 FormB 给 ZeroFreeAll，再 imprimitive 得 H。七项调用输入的第七项为 W。此为充分切口，非语义最小性证明。

### 实际回链决定保留与冻结

TopShape.shape_closed_link_n_of_green → selection_closed_of_wu_decay_alt → finXC_of(hWu,hRF) → closed_finX_of_gapHyp → complementFive_closed_of_image_v0 → ComplementCountFamily → DivisionKernelConstantBounds → closed LinkDIVt → topDesWin。HypothesesNonemptyOfUnramifiedExponents 又实际以 GlobalTheory.wuDecayOfGap、rowsFinDim_link 等供给非空 HypsAlt。因此 WuDecayOfGap 不可整体排除；第677–708章只保留为候选支撑，不因名称相关即继续扩写。下一步优先定位 GlobalTheory.wuDecayOfGap 与 finXC_of 的真实证明体及其量词；若直接依赖不足以确认 FoldOK/LatCount 等分支，则暂不投入。第211章反例仍待 proof-term 隔离，不能仅凭搜索结论删除。

### 经典定理引用规则

本轮实际重新查阅 NIST DLMF [25.15.4](https://dlmf.nist.gov/25.15.E4)、[25.15.5](https://dlmf.nist.gov/25.15.E5)、[25.4.1](https://dlmf.nist.gov/25.4.E1)、[5.2(i)](https://dlmf.nist.gov/5.2.i)、[25.15.9](https://dlmf.nist.gov/25.15.E9)。导子分解和本原函数方程、Gamma 无零点、zeta 反射、非主字符在1的非消失采用直接引用，核对模1、极点及归一化；25.15.9不等同整条实部1。局部 Langlands、Selmer、几何等仅凭名称不视为引用闭合，必须准确定位定理及强化假设。不再重证已核验的经典事实。新颖主估计和共同见证不可略去。

### 固定源码实际读取证据

以下相对于 src；同名文件按目录区分，固定 ref 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
| 路径 | blob |
|---|---|
| Main.lean | dbd5db70bc11b35f18fa5751216ab335321e7bfc |
| Statements.lean | 1cd1bce93344065936b2b392b23306254e0785ef |
| Supplements/Kernels/MainTheoremsAll.lean | dfba1103254494332179b9c893fabe94ac6a45a1 |
| Supplements/Kernels/MainTheorems.lean | 6a542d7ce969a791fd12ce575f587e6bc29044bf |
| Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean | ee340012ab19713a8acfecf8adc6a331cbc2f1a4 |
| Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean | 6ac769568b67f85f33565ba3e1eef7b91f53c55f |
| Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean | 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1 |
| Development/AutomorphicArithmetic/CharacterBoxes/SupplyChi.lean | 339885b77069601fb716a60739369805241e8222 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean | f769999ac5e49241993e5efbf81e4d2cded18acd |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GaloisRepresentationsOfThetaLift.lean | 869a5e68fcff90c1ee29a6dae75594ed8a59ada9 |
| Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean | 268786576f96cb5a2cea5fab2da4cf4f291c1116 |
| Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 |
| Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TopMainZj.lean | 23b7a05606074da30e6f8eb3b3821e877a968d3e |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean | a13ba1f8c38d4dbf2ddd809fbf9610a007936c24 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean | 42abe20ee235820aaa924dbabce5e1d2c2540380 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopPlug.lean | c51cb6b5bd4bf2944ace89e00a2990da16bd519a |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean | 3f791ca182db235c4a8ff582d3f038019320d5cd |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShapeAlt.lean | 0c6a19a019a55bd4e8b070c0384d8840cf4cd890 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SelectionClosedOfWuDecay.lean | 55129a90ee28157b249146f297a1b55423f13110 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FinXRowOfGap.lean | 1c7c6747b39a81da1bd3ab5ecbb2cd87ccdfd3f1 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HypothesesNonemptyOfUnramifiedExponents.lean | c0ce994aa86f737b707b5617fb10bcfb35c0117e |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Hyps.lean | 7e51220c82d43cf3a9345e87a9aa8751b38a5a25 |

### 交付边界

本轮不是新的独立 GRH 数学证明；I 是已完成的逻辑归约，II–V 尚未闭合，H 未由本书无条件证明。外部历史报告未在本轮重验，固定镜像未做 Lean 内核重放；不可将外部核验直接当作本书验收。实测本地 xelatex、latexmk 存在，但 git ls-remote 因 GitHub DNS 解析失败，整稿未编译。现有 GitHub Actions 自动构建并保存 PDF/log artifact，未确认新运行或二进制产物，不新增 PDF 路径；原有自动化配置未改。

## v0.165 — 确认 FinXC 实际依赖与全有限位角色相容（2026-11-25）

基线 `7dc4b5b50813519b14b287081cab1019b5f9cb88`。遵循 v0.164 工作单，实际源码直接调用确认 FoldOK/InHH 属终端路径后才继续原第708章；不新增文件或编号章。正文 [e37cb4e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e37cb4e5ae58ffe3e7dc99088b311820eebfd4be)，记号订正 [4760081](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4760081554376e5c135535b5e2c92a91510d5c1c)，最终 blob `8b2f9edd3a39ccf1aac1c6f55ffb11a6d7a5a8fa`，本节6028字符（后有少量记号订正）、原8章、117个唯一标签，环境及新增引用检查通过。

### 真实证明路径（直接调用而非完整内核可达图）

- GlobalTheory.wuDecayOfGap → wuDecayOfGap_holds' → UniqGapOfBmu.wuDecayOfGap → WuFinal.wuDecayOfGap_of_uniqGap → LocalUniquenessReduction.wuDecay_gap；实际输入为 BesselMapUniqGap/UniqGap、BesselNVGap、CoefWeightedLoc、WlocExists、QuotProdK、NUnimodLoc、LocScalarStep。WuDecayOfGap 对所有 D、GapHyp、X 同时给 WuDecay X 与 Integrable ph，不仅局部衰减。
- finXC_of → finX_holds(hWu,hRF,FinLeviC,IotaKer)，隐含 Fact CoefWeightedLoc；固定同一 T.X,T.Y，每 u 实际使用 FoldOKC_holds、InHHC_holds、neatKu_full；再由有限维 HHX（Schur 正交、局部 phLoc 可积、RowsFinDim）、fibFin、pairIndep、Greal、VolPos 给 finX_of_neat，含 sharp 双射、puLin、cdEx 等。故不能将 FoldOK 判为无关；也不能把 L² 一项等同 FinXC。
- FoldOKC_holds → foldOKC_holds_of(KsetSplit,UnipotentConjugateInLevel,RatLevi,PsiProd,iUnfoldAll_of)，后者实际还用 FinLeviC、NOCocompactC、NDense；InHHClosed 的组装另用 FoldReadyX、SratFund、MultPoly。InHHC 还用 FundBridge、PserMeas、PserRph、ArchimedeanConvolutionFixesInvariantL2、IdempotentFixesInvariantL2。所有供给必须与同一 X,Y,hK 对齐。
- 本轮按必要性追踪到 HermitianETransportInvariant.unipotent_in_level_of_psi，实际还用 PsiDd（PsiTrCore、DdTraceCore），不是仅局部整性。经典不同理想迹对偶、CRT、有限维 Riesz 与 Schur 正交直接引用，不重复构造整个理论。普通 Bessel 唯一性不得直接替代 BesselMapUniqGap 的完整定义；尚待核对实际强化条件。

### 实质纸面重构

1. lem:fold-codifferent-character-708：基域不同理想 d_F 扩张至 E；y∈(d_F O_E)^(-1) 给 Tr_E/F(oy)∈d_F^(-1)，Tr_E/Q(oy)∈Z。非零整数 N 清分母，由 CRT 得 IntAf 中 t=iota(o)+Ns；无限位 CM 嵌入加共轭之和等于绝对迹。故 psi(t iota(y))=1，且在 Iad 线性张成上为1。精确对应 DdTraceCore、PsiTrCore 和 PsiDd，不把基域不同理想与绝对不同理想混淆。
2. prop:fold-level-global-character-708：GoodC 取所有 basisApprox、xu_z 见证之积且与 g 互素。由 C e,C f,C z 在实际格内，先取 C^2 倍消除有理旗标系数分母；b_i 的正交修正 v_i=C²b_i−Σ h(Ce_a,b_i)Cf_a 与 C²b_i 模 gL 相同。由原 N 的过滤及 Bézout 消去 C 幂，建立 K2 三项同余。根和差 Δ=A0−B0 满足 C²Δ∈g IntAf、A0∈IntAf；源 Lam_split 与 aaD 相邻理想比、末项权给 B0∈Iad(d^−1)，而非冒称 B0 整。于是 psi(Δ)=psi(C²Δ/g)=1，以 pC²+qg=1 推 psi(Δ/g)=1。全有限位角色相容在实际格运输、整配对识别的前提下得到纸面证明，补 v0.163 的水平素位之外缺口。尚未独立核验整个上游。
3. 不继续无回链的扩写；下一切口取真实 iUnfoldAll_of、MultPoly_holds、InHHC 的实际供给，并对照既有章节。I 逻辑归约已完成，II–V 整体仍待闭合；不计百分比、不称独立完成 H。第211章反例隔离仍待内核证明项审计。

### 固定上游本轮实际读取（路径相对于 src）

| 路径 | blob |
|---|---|
| Development/AbelianVarietyTheory/Proofs/FlagMeasures/WuDecayOfGap.lean | e0b82c4c36ac560e732f79a4ee4970139bc65083 |
| CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/MultiplicityOneUnitaryBranchingOfGapHyp.lean | 3f064ae4bf85691c48ed9b2482e69c09069403c0 |
| CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/WuFinal.lean | 4b7182f745b687cc3adc09cff501b615991ee92a |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/FinXClosed.lean | 2ba9664309209b107b9590b6338b80c975f27d3e |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/FinXHolds.lean | 0e1250d805a862f15a06fcc8bf9530ed7df3f5c5 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/WuDecayAll.lean | 54e6a5ca6fd3d558e1e2a9ee79521845c2c76ae9 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/FinLevi.lean | a3bddcc84fa625f101b0efcb78743dcb759ebd3b |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/IotaKerHolds.lean | ed1dda3f06454d6e25373f286c5ae96d8b990bed |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/NeatTies.lean | 247aa28d28d29e1a1c45fa55e570a5ab553e782e |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHClosed.lean | 24a3eabb2cf51ee02aef1287207af60e6bb3797a |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedVolumeStatements/UnipotentInLevelSubgroup.lean | a2acc660a46841fe7f4f2842264cca29dc1b8d1f |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/HermitianETransportInvariant.lean | f04ac05788191fd5a12f12b016a05523918fd3bc |
| Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/PsiTrCore.lean | d52c482203f3e99a48e536af98d2038c6fde5a2a |
| Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/DdTraceCore.lean | 4cce30683395f0930896900b539ca339ea378a83 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/LevelCore.lean | 327a3e6c399a9da51fd360159b184339478492ac |

另外通过固定源搜索确认 iUnfoldAll_of、MultPoly_holds、BesselMapUniqGap 等调用位置，未将搜索片段当作完整证明体。RightInvOfLattice 全文件请求曾发生远端断开；后续应重试核对。

编译：本轮实际执行 command -v xelatex/latexmk，均存在；git ls-remote 报 Could not resolve host: github.com，不能获取完整工程。原工作流仍构建并保存 artifact，不宣称最新 PDF 编译或推送成功；不新增 PDF 路径、未改自动化。Lean 内核及独立复核未执行。

## v0.166 — 主链 IUnfold、MultPoly 与 InHHC 实际接合（2026-11-25）

基线 `51d36555857cacc0ed2db24dce4cb213980e2243`。遵循 v0.164 工作单，在原第708章回填三个已经确认属于 FinXC 调用链的证明接口；不新增文件或编号章。正文 [73def6d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/73def6d3d8802c6d450679bb13f847ee514f1a54)，回读 blob `48dfd34a667b4767b2f9b5f1dac27b97527d0e7f`，新增6722字符，8章保持、121个唯一标签、新增交叉引用及环境配对静态检查通过。

- prop:scompact-source-cover-708：完全沿 RightInvOfLattice.sCompact_of 的实际 FinLevi、ClassFin、NOCocompact、NDenseAt 组装。K=x_u K2 x_u⁻¹；有限 Levi 双陪集代表 r_j，先除有理 Levi γ，再以有限位强逼近选 ν，最后以 NOCocompact 选 η（η_f∈K），得 (γνη)⁻¹s∈C_N H∞ × (K ⋃_j r_j K)。不以抽象 Godement 紧性替代真实子群与格识别。SinfSection 可复用原可测截断，前提是实际乘积 Haar 识别；ColBound 取有限列代表算子范数最大值，保留列连续性与酉等变。
- prop:tau-trans-source-708：同一有限位格子对象，B_v(x)=g_v B_v(x')；经典 Gram 行列式及外幂奇异值界，取 1/(2fj) 次幂、下确界及 min(1/2,·) 截断，精确 tau1(x)≤tau1(x(g,1))L(g)^(1/f)。签名矩阵给 L≥1；q_max≥1 时 N1≥4n²，全部正定时 L=1，保留紧分支。复用前章乘重定理得 |A| C_Om / min_CC(tau1)^(4n²f) × L^N1（非空 CC）。LatCount、ReductionTau、DistTri 和实际 OmCover 坐标识别仍保留，未宣称格点计数已证明。
- thm:pser-convolution-inhh-708：FundBridge 直接从指定 fund_spec 识别，不另换基本域；折叠给绝对收敛、可测、L²、代表独立。原始 ph∈L¹（不是紧截断 α），A(y)=Σ|Φ_T(δy)|，Tonelli 及商右不变性得 ∫_F∫|ph(z)|A(y(z,1))=||ph||₁ Q；有限积分允许交换复级数，坏集经可数平移提升至环境 Haar a.e.；有限位 e=1_K2 conj(χ2)/μf(K2)，右角色给逐点再生。弱积分规范下，任意有限测度 B 的绝对界 ||ρ||₁ μ(B)^(1/2)||w||₂ 给 Fubini，指标函数测试及 σ 有限性识别 a.e. 卷积，进而 Rph[P]=Re[P]=[P]。对应 InHHLeaf.step_sub/fix_of/pserRph_holds 和 InHHCut.pser_Re/inHH_of；保留实际 R/Rph/Re 规范和双侧 Haar，不把任意符号卷积当作源算子。

经典输入直接引用：外幂奇异值乘积及 Gram 恒等式、Fubini/Tonelli、Cauchy–Schwarz、商 Haar 积分（G. B. Folland, A Course in Abstract Harmonic Analysis, 2nd ed., 2015, Ch.2）。只重构其具体参数适用与传递，不重复整个经典理论。

### 固定源实际读取（路径相对于 src/Formalism/LocalToGlobal/SiegelLatticeTheory）

| 路径 | blob |
|---|---|
| HaarTransversals/UnitaryHaarProducts/RightInvOfLattice.lean | 6bb9018fc9eea5ed616f7f62e502e6dfef0831b7 |
| HaarTransversals/UnitaryHaarProducts/IUnfold.lean | 20deb3e16218dce2763358c37fd9e8bde3258d8c |
| ClosedVolumeStatements/WuDefiniteHolds.lean | dc12d0dd4df0153eb625e2b12a9be8f0d7ff609c |
| HaarTransversals/UnitaryHaarProducts/InHHFinal.lean | bdd9d13081c9ad1081919a4e981af96a2f8efb5e |
| HaarTransversals/UnitaryHaarProducts/InHHLeaf.lean | 75897edaa6ba56bab0e0d8350ecd4f5e1fac569b |
| HaarTransversals/UnitaryHaarProducts/InHHDef.lean | 506b5e4a26907573bc2bcc7a5b349a33fcc6fb3b |
| HaarTransversals/UnitaryHaarProducts/InHHCut.lean | 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0 |

搜索确认实际下级调用：UnipFinal.noCocompactC_holds → latStepC_holds；SlabNDensePf.nilradical_strong_approximation；LevelSubgroupProperties.LatCount_holds → lattice_count_all；SCompact.omCover_holds。未将搜索片段当作已完整读取的证明体。

剩余：I 逻辑归约完成，II/V 的 FoldOK/InHHC 传递接合推进，真实 ClassFin、NOCocompactC、NDense、LatCount、ReductionTau 等供给仍待核查；FinXC 的 NeatKu、HHX、IotaKer、VolPos 仍须原对象识别；III/IV 的 Row0b、RecTExists、VWin 未整体闭合。继续按最短终端回链，不扩写未确认分支。第211章证明项隔离、独立 Lean 内核重放未执行。

编译实测：本地 xelatex/latexmk 均存在，git ls-remote 再次返回 Could not resolve host: github.com；未取得完整工程，未编译 PDF。现有 GitHub Actions 配置保持，编译产物尚未确认，不创建新 PDF 路径或宣称二进制已上传。原自动化配置未修改。

## v0.167 — 格点分离、精确装填界与幺幂群逼近（2026-11-25）

基线 `c1a7fc21f7ceb9188ed7fced9802e63f99ffb0a7`。依 v0.164 反向工作单，仅处理 v0.166 已核实的 LatCount、NDense、NOCocompact 与 HHX 接口；不新增文件或编号章。原第708章正文提交 [8ea02d5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8ea02d5e2d7b245459a2d9caa0210c74a8587c31)，回读 blob `0ccd113ac3e0cac0871ed971bc716da31f92bcec`，新增6811字符、原8章、125个唯一标签，新增环境配对及交叉引用静态检查通过。

### 本轮实质性重构

- thm:latcount-separation-source-708：设真实满格 Lambda_x,Lambda_y，DualIncl，非零 delta 映 Lambda_y 至 Lambda_x。取秩 k 的像格 B1 与核 Hermitian 正交格 B2 的 E 基，实际指数 I1,I2；共轭系数行格 Q 与像坐标格 R1 均包含 O_E^k。D=R1 的整点积对偶，经典局部 Smith 指数等式 [O:D]=I1；任意 r∈D 定义消灭核且在 Lambda_y 整值的线性泛函，非退化型与 DualIncl 给 B2 中代表，故 D⊂QM。M=(h(b_a,u_c)) 非奇异，Minkowski 余体积变换给 |Norm(det M)|≤I1 I2。实际无限位 D_v=J_v times columns(b)，ker D_v*=ker A_v；正交投影与外幂范数界给 Gram1·Gram2≤||A_v||_HS^(2k)|phi_v(det M)|²。乘各位，源 ht/size 的真实指数分母及 CM 范数公式消去 I1,I2，得 prod ||A_v||_HS≥(tau_x tau_y)^f。没有假设全局格自由或将不定型改为正定型。
- cor:latcount-packing-source-708：实际有限位保格条件使有理矩阵之差映格，分离至少一位距离 rho=tau_x tau_y。源 BoxBound 的 R_v=sqrt(n)exp(r_v)，乘积开球半径 rho/2 两两不交；欧氏体积比得 |S|≤prod_v((2R_v+rho)/rho)^(2n²)。rho≤1/4、R_v≥1、实位数 f，得到 LatCount 精确常数 (3sqrt(n)/(tau_x tau_y))^(2n²f) exp(2n² sum r_v)。实际 Lf/IntAf 与满格、对偶识别及 symD 归一化仍需核对；不声称完全消除 LatCount 的底层识别义务。LevelSubgroupProperties.latSubEquiv 逐字段相同，tau1 不另设。
- prop:ndense-nococompact-source-708：在真实旗标代数群及 adele 拓扑识别下，Cayley c(Z)=(1+Z/2)(1−Z/2)^−1，逆 2(n−1)(n+1)^−1 为一致有限多项式；适配矩阵空间的 skew 条件为 F 线性，经典加法强逼近经 Cayley 给 NDense。若采用源直接路线，SkewHermitianApproximation 先将误差模数扩大 2m_Jm_Jinv，再 skew 投影，不能忽略素位2。引用经典幺幂 adelic 商紧性，取 C，有限位投影以有限 q_j,f K_N 覆盖，q_j 取有理点；(x,1)=γc 且 c_f∈q_j,f K_N 时 γ_f q_j,f∈K_N，x=(γq_j)_∞ q_j,∞^−1 c_∞，故 C_N=⋃ q_j,∞^−1 C∞。精确水平需 K_N=N_f∩x_uK2x_u^−1，保留实际点及拓扑识别。源 UnipFinal → latStepC_holds → PrincipalCongruenceMemLevel 的逐级清分母路线仅保留证据，不重复证明。

经典结果采用局部 Smith 指数公式、Minkowski 余体积变换、外幂范数、欧氏体积缩放、加法强逼近/CRT 与幺幂群 adelic 商紧性。Borel 1963 原文文献条目核对：https://www.numdam.org/item/PMIHES_1963__16__5_0/ （DOI 10.1007/BF02684289）；本轮未重读整篇或逐页核验其所有假设，不能视为整部原证明独立复核。

### HHX 真实切口

RowsFinDimLink.rowsFinDim_link → automorphic_forms_finite_dimensional → RowsFinDimOf.rowsFinDim_of。RowsDef.RowsFinDim 的量词包含真实 fund、R、局部常值且支撑 Kset 的 e、局部酉不可约表示、正式度、单位向量、phLoc L¹ 及真实算子弱积分，输出 HH 公共不动点有限维。RowDictPf 的 Schur 正交正式度与 phLoc 加权积分是输入，不是有限维性本身。RowsFinDimOf 采用 ph·e 与检测核 ph·1_Kp/μ(Kp)，Kp 为实际保持 e 左不变的紧开子群，不随意取 K2；还须 Core、CuspAdel、ConvRep、RepOfConv、FiniteDimensionalFromLinearForms。下次优先查实际尖点消失/紧集检测和相应有限维引理；不重复一般自守理论。IotaKer 未推进。

### 固定上游本轮实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/UnipFinal.lean | b5699b7b1ae134f2b5c1253bd03fed89b1fae57f |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabNDensePf.lean | ebdd289bf36b5ca1f467fd7ddc63d007f143491d |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/RowDictPf.lean | 36ba24d4b9003ec478394baf7f659dbe9fb5d2fb |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedVolumeStatements/LevelSubgroupProperties.lean | bfe25b077beb4bd3e814c584947cce7bcc8b77fb |
| Formalism/PeriodIntegrals/OrbitalBoundsConclusion/LatCountG.lean | 2a88e018826ac8617916fa2a0c63cb5ff1645397 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/UnipLatStepPf.lean | fdd2e206f969059d376a6ba99b2ed41cb5aedff1 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/RowDictCore.lean | c7a77954413824514afdf4de3d458c4bf1b5de53 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/Assemble.lean | 94786e8b47b76b3ed62271a65f244f245bcbf6ca |
| Formalism/PeriodIntegrals/LatCountG.lean | 5ede843acbee1ced1cde98e1cd21e8093a1ce5a1 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SkewHermitianApproximation.lean | 81e608f2490fc4f0c793d2f2f4300fb0497e51a3 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/LatCountAllOf.lean | bf3e13912e67f0c8894c2a33e70ee25546df4cec |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/IndexDefs.lean | f1938d2a648e11631dbcee7a8b25955ea1c7f7c1 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/PackLem.lean | f0c690afcabb3bbdf0b5763745d57527a2638f99 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/LatticeIsDiscreteGroup.lean | c3db233b564f493876e2e15121d6815d2bdc1f21 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/PrincipalCongruenceMemLevel.lean | e96bdda3ee2dadb1dc63398655525e158145302d |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/RowsFinDimOf.lean | dd7dd2d453a74945471c522a63135a4487f5496b |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/IndexOf.lean | 98bff850a500e0694a34ab2ac01f7076cf8ed998 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/ArchIneq.lean | 08b8f06c11f14974b6c6cc47ad92910f81e29a7e |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/SepDefs.lean | 9bb1a06dc6df39a52d2cee3f9f0bdbeacf25dc15 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/ArchPlace.lean | e3d665dd302d8e94f0bbed558d2e0b4981a4f525 |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/DualIncl.lean | 6679409930a5f60dbbc5665e50d764fd2bc3390c |
| Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeCountingBound/IndexDet.lean | 8d69aa8686c05c01e2957f73b03818f4ea71deb8 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/RowsDef.lean | 713c562806ba024c53e9545072004dc59435091e |

本轮读取含全文或关键段落；RowsFinDimLink、AutomorphicFormsFiniteDimensional 仅通过搜索片段定位调用，下轮读取证明体。I 逻辑归约完成；II/V 主链接口推进，III/IV 未闭合，五板块整体无条件证明未完成；没有 Lean 内核重放或第211章依赖隔离。编译实测 xelatex/latexmk 存在，但 git ls-remote 返回 Could not resolve host: github.com；现有工作流保持，未取得新 PDF 或 log，不宣称编译或 PDF 推送成功。原定时配置未修改。

## v0.168 — HHX 有限检测与 IotaKer 商空间消核（2026-11-25）

基线 `3619fc8ecff8677204fdbe87654f164e69603bf7`。按 v0.164 终端工作单，沿 v0.167 已确认的 RowsFinDim / IotaKer 实际调用，原第708章补四项证明接口；不新增文件或编号章。正文提交 [b431555](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b4315557a0ddabe849e31f4b11d383c23a0de7e7)，回读 blob `603fe248d96c030d4fb81ca4d4cb008db8f68cce`，新增8132字符、原8章、130个唯一标签，新增环境配对及交叉引用静态检查通过。

### 实质数学重构

- thm:hhx-compact-detection-708：实际 CuspAt 量词（同一概率测度适用于全部 h,z），phi∈L¹ 支撑于开闭 O，选择 alpha∈C_c(O)、||phi−alpha||₁≤1/8；统一紧支撑 B，epsilon μ(B)≤1/8，再取 C；紧集 K 上乘重≤|Γ∩KK⁻¹|，由基本域展开和 Cauchy–Schwarz 控制积分。远区概率平均与小共轭平移给 |T_alpha h(x)|≤epsilon∫_B |h(xy)|；近区有限采样 p_i 消失给 |T_alpha h|²≤eta S，eta μ(C)≤1/8，μ(D∩ΓC)≤μ(C)。双侧 Haar 商右平移、Young 给两个误差积分各≤S/64；S=||h||²₂≤5S/16，故 S=0。常数与采样点不依赖于 h。
- cor:hhx-finite-rank-detection-708：线性检测 ell:H0→C^m，ker ell⊂ker r (r 取 L² 等价类)，dim im r≤m 且闭；原算子 Re Rph 的像经有界 L² 稠密与连续性进入该闭包，HHX 公共不动点包含于其中。真实检测核 varphi=phi·1_Kp/μ(Kp)，Kp 为 e 左不变的紧开子群，varphi0=phi·e，Schur 卷积给 varphi*varphi0=varphi0。L¹ 平移连续性与有界代表给卷积连续，Fubini 给逐点再生。必须保持实际弱积分规范、正式度及 L¹，不将点值定义于任意 L² 等价类。
- prop:cusp-adel-transfer-708：真实有限类数、CongK、CuspInf 下，按有限双陪集 s_j 选择水平 M_j，C=⋃ C_j×s_j Kp；x=γ0(y,s_j k)，近区由有理提升进入 C，远区概率 ν 通过 m↦γ0(m,1)γ0⁻¹ 推前，小共轭为 (y⁻¹my,1)，有限位平均给右 Kp 不变、实位切片的 Γ(M_j) 不变和 phi 再生，从 CuspInf 给全部 z∈O 的平均为零。实际 CuspInf 仍依赖 GeoInf、Avg、Sel，不能笼统引用 Mahler 就视为完成。
- thm:iotaker-quotient-cancel-708：同一目标格 q 和旗标 U'，原 t_i.lin=n_i m_i ell_i c_i；ν_i=ell_i⁻¹m_i ell_i∈目标 NLam。gamL_autLz_bij 满射给 G_i=isoG(g_i) 与 c_i 在 U'^perp/U' 上相同，c_i⁻¹G_i∈NLam；取 γ_i=g_i⁻¹，经 n_i(ell_i G_i)(G_i⁻¹ν_iG_i)(c_i⁻¹G_i)⁻¹ 得 t_i=act(q,γ_i,s_i)。IotaRepC 与 iota_act 给 iota(t_i)=iota(s_i)λ_q(γ_i)⁻¹。两次等值消去并由 gamL_levi_bij（NeatKu）单射给 γ1=γ2；取 y=c1⁻¹x，两个商同余相减即 (c2 c1⁻¹)x−x∈U'。不是整个 V 上 c1=c2。XLeSpanEXLam.pair_step 的共轭及相对变换明确记录，但 Th_move、scal_move 及实际 IsLift 等仍待核验；不宣布 PairIndep 整体闭合。IotaRepC 的实际 Good、旗标同余与有限位剩余 Levi 运输及两个 GamL 双射的供给尚须核对。

### 本轮实际读取的固定源（相对于 src）

| 路径 | blob |
|---|---|
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/AutomorphicFormsFiniteDimensional.lean | 42e8bfe23f62d6f18425f02dd6e89f9d2c52aba2 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/FiniteDimensionalFromLinearForms.lean | 2d5705a504210671ef4037e256653cd9c960a3a9 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/CompactIntegralBoundedByQuotientNorm.lean | db2e8b53349141c827aa69d46d45ec56cfc3458b |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/ShortIsot.lean | 5822a1e7f850c0b5881addc27e94fbbde069d613 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/PBAdel.lean | 3e2fe0abcaa843be042af584b07b2f14b4cfd665 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/CuspidalAtInfinityOf.lean | d1b67c148e135e4f3be93e2324039e78cbb4952e |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/IntegrableMulBc.lean | 5e51e0e6ba961055b3134423ab574881a99a614f |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/IotaKerHolds.lean | ed1dda3f06454d6e25373f286c5ae96d8b990bed |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/IotaKerCore.lean | 04d4311877a73b65f1857676e4bb88d11ddc0912 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/XLeSpanEXLam.lean | b56801c9dcf704a294a9a246f7bbfc658f39ac56 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/AmpIota.lean | 34dae58d68cd93a696b2a1755109c6a64d07b4c1 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/ActMass.lean | f12faa979e7adcc31663ebea1b9df0374fabebb0 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/ToTermAct.lean | 6608b44a68fe7ccacaa7ff7c9f6c5580804b65e3 |

继续直接引用经典 Haar、Young、Fubini、有限维商及闭性，不重复发展。下一优先级是 Sel/GeoInf 的实际实位输运、GamL 满射与 NeatKu、PairIndep 的真实条件，以及主链共享的实际格与有限类数识别。I 逻辑归约保持完成；II/V 的接口推进，III/IV 未闭合；H 未由本稿无条件证明。未进行 Lean 内核重放及第211章证明项隔离。

编译：本轮实际 container 中 /usr/bin/xelatex、/usr/bin/latexmk 存在；git ls-remote 返回 Could not resolve host: github.com，/mnt/data 无工程。远端现有 .github/workflows/grh-closure-tex.yml 已读取，push/dispatch 双入口编译并保存 PDF/log artifact，contents:read 不会推送 PDF 至分支；当前 connector 未提供 workflow dispatch，未更改工作流、不新增 PDF 路径，未确认新编译产物。原定时配置未修改。

## v0.169 — Sel 尖点平均消失、GeoInf 与 NeatKu（2026-11-25）

基线 `8af8be208475f7fa114c50934759e2a2741ddc5a`。严格沿 v0.168 的 HHX、IotaKer 回链，在原第708章回填五项接口，不新增文件或编号章。正文 [ab992f0](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ab992f0d4da8b2c45dde2121ce02af4996a4075b)，blob `c1cf19928a98b13495cda3436d2ec9ebd4a8a53c`，新增7646字符，原8章、136个唯一标签，新增引用及环境配对静态检查通过。

- thm:sel-cusp-annihilation-708：ParData 的小共轭条件下，Q_s 作用在左 N 与 a(R) 不变有界连续函数空间；相位差链式相加与 phi*phi=phi 给幂等，min(2,|s−s'|c(y)) 支配给算子范数连续，不需 phi·c 可积。t=π/s 使相位反号，L¹ 平移连续给 ||Q_s||→0，非零幂等范数≥1、R 连通给全部 Q_s=0。冻结高度 F_r(y)=F(a(r−H(y))y)，用 Fourier 反演测试函数及 r 平移的绝对 Fubini（界 ||phi||₁||F||∞||rho||₁），得到连续函数 ψ(u)=∫phi(y)F(a(u)xy)dy 恒零，取 u=0。对应 selTw、idemZero、selP，不将尖点 Sel 与 Selmer 混淆。
- prop:realpar-small-source-708：J=J*=J⁻¹，W 非零全各向同性，p 正交投影，q=JpJ，pq=qp=0；a(t)=1+(exp t−1)p+(exp(−t)−1)q，H(g)=−log||g⁻¹w0||。对 x⁻¹W 重作投影 a'(t)，m=x a'(t)x⁻¹ a(−t) 在旗标各商作用恒等，x⁻¹ma(t)x=a'(t)；所有投影矩阵元≤1 给一致邻域。源实际矩阵拓扑下实现 ParData/ParPi。Avg 的右不变概率平均与再生经 Sel 消去，得到 CuspInf 的分析传递，实际 Avg/GeoInf 供给保留。
- prop:geo-inf-assembly-708：从实际 ShortIsot、CovSpan、CovPerp、Mahler、NCover 取统一 s0,η,b=s0η^(n+1)。递减短向量张成的维数给 W_j=W_(j+1)，取 t=s0η^j，s=ηt，rho=C1ηt+C2/t；s rho≤(C1+C2)η≤1，C3s rho≤κ。无短向量分支由零空间 CovPerp 得全空间覆盖半径 C2/b 再用 Mahler。记录实际 NCover 的 k=2Mc、Kc=4nk、C3=Kc+nKc²+1；两次逼近及二阶指数的常数，仍保留 NilpRep、格覆盖及 Hermitian 群的实际运输，未宣布 GeoInf 无条件完成。
- thm:neat-two-prime-708：满格局部 DVR 自由；剩余幺幂的阶为 p 幂，主同余核逐层商为有限 p 群，核交为1；有限循环群在足够深层商中单射。两不同剩余特征迫使有限阶为1。压缩 LemmaN 实际双素位消去。
- prop:neat-source-reduction-708：U=span(e,f,z)，W=U^perp，实际正性 posW_holds 给绝对迹正定，保格及固定 U 给有限阶。ProjModG 的 Gram 展开、互补幂等 e_w/bar e_w、K2 旗标及逆旗标、伴随配对给 (δ−1)^k(Λ∩W)⊂g(Λ∩W)；g=p1p2，应用前一定理得 δ|W=1，忠实有理运输得 γ=1。实际 Yu 稳定、hatv、reference_frame_congruences 与 Gram 展开仍须逐项核对，不把 NeatKu 当成任意水平无挠性。IotaKer 复用这一传递；GamL 满射与 PairIndep 的 Th_move/scal_move 仍需供给。

### 固定上游本轮实际读取（相对于 src）

| 路径 | blob |
|---|---|
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/SecondOrderExpAtInfinitePlace.lean | ce4593407a5861afb0288d479b16da26c42feab7 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/IntegrableMulBc.lean | 5e51e0e6ba961055b3134423ab574881a99a614f |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/RealParabolicDecomposition.lean | 96334c0777418d7fdb02566dc98ca773105bd01c |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/NilpotentSubgroupRepresentation.lean | 52833290f5592971cf74f3321da28935a315c155 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHFinOrd.lean | f3d975ccb017917b8c380ba74577004d6ae15a6e |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHGamUnipKu.lean | 1f03f6c541243742c240a0ab7f259c2f2bceeea5 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHGamUnipKuCore.lean | e631f9293d3190e40c5ac7e6404f10966f5b4be8 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHGamUnipKuGlob.lean | 5f0c1a303547bce6b51a898f21c95098038f745d |
| Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHGamUnipKuProj.lean | 5e0552077aa1977d56bb08129a403ffb5310c6a4 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/SiegelMassRatios/LemmaN.lean | ed0dd1992661705418cfd993d3875fae4696c63a |

经典 Fourier 反演、L¹ Haar 平移连续、Fubini、局部 DVR 格、正定格自同构有限直接引用；以上仅重构实际应用及非标准接口，不再证明一般理论。I 逻辑归约完成，II/V 接口推进，III/IV 尚未整体闭合；H 未无条件证明。未做 Lean 内核重放及第211章证明项隔离。下一步只核验 Avg、CovPerp、Mahler、NCover、实际格与参考向量运输、GamL 满射及 PairIndep。

编译：现有工作流仍为 PDF/log artifact 保存，而非提交 PDF 至 main；当前连接器未提供 dispatch。以实际工作流查询及本地可获取工程为准，不把静态检查视为编译或 PDF 上传。原定时配置未改。

## v0.170 — GamL 投影提升、有限纤维与 PairIndep 双向传递（2026-11-25）

基线 `dc90eb0961fa3ccac8432e2d647f1b16287302b9`。按 v0.164 工作单及 FinXHolds.finX_holds 的直接调用，在原第708章补三个定理/命题及七项接合清单；不新增文件或编号章。正文 [5b288a2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5b288a2895887ee5bb04fb0c6edf6727ca605832)，blob `9ed4cbb725819f2c946578150c052db243c09680`，新增7132字符、原8章、140个唯一标签，新增引用及环境配对静态检查通过。

- thm:gaml-projected-lift-708：U 与 U^vee 为双曲对偶，P=prV 为到 V0=(U+U^vee)^perp 的正交投影，V0≃U^perp/U。autLz 的代表 c 保格、保旗标各子空间、固定 z（不假设固定 e/f 逐点），gW(c)=(1−P)+PcP 在双曲空间恒等，在 V0 为诱导等距变换；逆 gW(c⁻¹)。源 mem_latOf_split 给 v∈latOf(h) iff (1−P)v∈L0 且 Pv∈latOf(h)，因而 gW 保格；ratMat、ratGL_UJ、ratGam 给真实有理元素，dict_K 的同一格恢复给 (hx_u)⁻¹g_f(hx_u)∈Kset。由此重构 gamL_autLz_bij 满射及忠实矩阵运输下单射。另一 gamL_levi_bij 的单射仍需 Good、mem_level_of_unitriangular、ncong_colDiff、colD_ku 与 NeatKu；不可混同两目标。实际格恢复和水平识别仍需逐项验收。
- prop:finxc-fibre-injection-708：非空纤维固定 s0，fib_data 给 ell_s=n_s ell0 μ_s c_s。诱导商自同构相同则 c_s⁻¹c_s'∈NLam，且 c_s 正规化 NLam；右差 c_s⁻¹(μ_s⁻¹μ_s')c_s' 与左差 n_s'n_s⁻¹ 均属实际双边商的子群，故 s=s'。单射入 autLz。源 automorphism_lattice_finite 要 SigOK、Tn>0、IsRowLat；也可由上项投影提升、固定 e/f/z 和绝对迹正定格自同构有限直接得到，保留源满格分解与 posW。不是任意不定格的自同构有限。
- thm:pairindep-two-invariants-708：相等 rowOf 给同一两格及 iota 相等；fib_decomp 给 t_i.lin=n_i m_i ell_i c_i，beta=ell2 ell1⁻¹、tau=ell1(c2c1⁻¹)ell1⁻¹，IotaKer 给 tau 在 X1^perp/X1 上恒等。实际 Apart=XLam+O_E z，UU 为两 Apart 之和；IsLift、NLam 给 z 差∈XLam，从而 UU、Hp、Xplus、Ylift/Ylift' 精确运输。IsRowLat 和 frame 运输确保 Xsp 包含于 spanE XLam。对 x∈X1^perp，m2 beta tau m1⁻¹ x−beta x∈X2；ThPairs 两个同余在 (n1,n2) 下双向保持，投影得 Th'=n1 Th，维数不变，因此 s0T 相同。SgRel 等价于 y−y'−a z_F−b z_G∈X_F+X_G；z 差进入相应 Xsp，保留同一 a,b，四个 Ylift 测试向量由 n_i⁻¹ 拉回，同余保持，原 IsScalar 给目标 IsScalar；交换 s,t 证明反向。对应 Th_move、scal_move、pairIndep_of；条件式接合，不声称 IotaKer 已无条件验收。
- FinXC 接合：hWu(D,hg,T.X) 同时供给 WuDecay 与 ph 可积，同一 Y=T.Y、Y.hK；neatKu、InHH、HHX 有限维、fibFin、PairIndep、Greal、VolPos 七项送入 finX_of_neat。Greal 由 star_Gflag 及 CM 固定域；VolPosC 尚待核对实际紧开水平与测度。不得各接口独立选择不同 X,Y 或 hK。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/XLeSpanEXLam.lean | b56801c9dcf704a294a9a246f7bbfc658f39ac56 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/IotaKerHolds.lean | ed1dda3f06454d6e25373f286c5ae96d8b990bed |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/ActMass.lean | f12faa979e7adcc31663ebea1b9df0374fabebb0 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/NormLinks.lean | da4f853378251df64c0145a08068d4f0ce6cd966 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/NormClosed.lean | bcf8e241cf502c5afc8b0afa5f371094437d26bc |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/LatSpanLeSpan.lean | 9831f2859e6ce3506f7a919c85c9f38bfd5f1181 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/LatDict.lean | 0c2d7a84f8df16a8ef2033720512f51b42012a4b |
| Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SaturatedPf.lean | 9f0bb33e8bc9145e042e1f983b23606fd45ca9be |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/FinXHolds.lean | 0e1250d805a862f15a06fcc8bf9530ed7df3f5c5 |
| Formalism/SharpRestriction/CuspSpanNormBounds/IsPrimitiveSub.lean | 5806b474f3381b159d9d80ba86547df0eb0cb4ab |
| Formalism/PeriodIntegrals/OrbitalBoundsConclusion/AutLzFinite.lean | 6a91c34bc82514966ef1eaf3224d285416057013 |
| Formalism/PeriodIntegrals/AutLzFinite.lean | 6699616cd08570a80e704e8a16b7c463d7761e56 |

以上读取全文或关键段落；采用经典双曲分解、正交商、有限维线性代数及正定格自同构有限，不重证一般理论。下一步优先检查已确认的 CovPerp、Mahler、NCover、Avg、实际格恢复与 VolPosC，并把 FinXC 送回 ComplementCountFamily，不继续任意扩写 NLam。I 逻辑归约完成，II/V 有实际传递推进；III/IV 未闭合，H 未无条件证明。未执行 Lean 内核重放或第211章依赖隔离。

编译本轮实际运行 command -v xelatex/latexmk 均存在，/mnt/data 无工程，git ls-remote 返回 Could not resolve host: github.com（退出128）。现有工作流未修改，不能宣称新 PDF/log 编译或推送。定时配置未更改。

## v0.171 — VolPos、CovPerp 与 FinXC 到 adm13 的真实族传递（2026-11-25）

基线 `1783cae88feb6066f0f6239c85326dd4ea4a4291`。继续按第548章终端反向工作单，仅补 FinXC 实际输入及上游真实输出；原第708章正文 [b425614](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b4256143986b81a2c70abefd0c8d0d96b1a9984a)，blob `734d71faa2085f3ac13ebdd1bf9a546307c0a126`，新增6553字符，原8章不变，144个唯一标签，新增交叉引用及环境配对静态检查通过。不新增文件或编号章。

### 实质性重构
- prop:volpos-fund-source-708：NOinf 可数子群、IsSFund、实际 muN 支撑及左不变、有限测度覆盖 C 下，假设 FN 零测度会由可数平移覆盖推出整个非零 Haar 测度为零。有限性用 P_gamma=C∩gamma⁻¹FN、Q_gamma=FN∩gamma C，左不变给同测度，基本域唯一性给 P_gamma 两两不交，故 0<muN(FN)≤muN(C)<∞。Hinf 紧性与非零 Haar 给 0<muH(Ginf)<∞，K2 的正有限体积由 LevelSubgroupNormalized；源 Full.volN=volK2·muN(FN).toReal，volH=muH(univ).toReal。避免对无限扩展实数直接取 toReal 当正数。NOCofiniteC 复用幺幂紧覆盖，HFiniteC 来自 SCompact.hFinite_holds。Avg 的不同算术交子群仍需实际识别，不混同 NOinf。
- thm:covperp-trace-transfer-708：实际 Transp 给 CM 坐标 A_v、签名 J_v 和绝对迹因子2。S=O_E^n∩W^perp 饱和，M=A(S) 是真实实张成中的欧氏满格。非零 z∈M* 的整数泛函经无挠自由商延拓，再由绝对不同理想的迹对偶表示 d。统一 D·d_E⁻¹⊂O_E，c1 J⁻¹ 整，c=Dc1；u0=conj(dJ⁻¹)^t，cu0∈L，2JA(u0)−z 正交于 M，故 2A(u0)−Jz∈W 的实扩张。u0 不在 W，否则 z=0。原 W 覆盖半径 rho 与长向量 t 条件给 t≤rho+(c/2)||z||₂，2rho≤t ⇒ lambda1(M*)≥t/c。直接引用 Banaszczyk 1993 欧氏格转移定理 mu(M)lambda1(M*)≤dim/2，得到实际坐标覆盖半径≤Nc/(2t)≤(N+1)c/t，N 为环境实维。保留零维情形与因子2。对应 LogBallEstimates.covolume_orthogonal_complement、TransferenceCoverDiv；在真实 Transp 识别下可消去 GeoInf 的独立 CovPerp 假设。其余 CovSpan、ShortIsot、Mahler、NCover、Avg 及实际算术水平仍待验收。
- prop:finxc-selection-adm13-708：真实 SelectionClosedOfWuDecay 中 jGap、rRows 的 miStar、jOn 三条输入在同一 D3(3,A) 及同一 sel/selS/selI/selJ 下组合。finXC_of 对实际 selS.toSTies 供给 FinX，保持 GapHyp 阈值 b0；rRows 给 a0，jOn 给 y0，Closed.and 先合并外层 epsilon1、K，随后每个 Fm 取 x*=max(a0,b0,y0,sel.1,Fm.x1+1)。x≥x* 对所有 i 保证真实 adm13，得到 ComplementCountFamily，不依 i 另选阈值，不称 x* 对所有 Fm 统一。
- adm13 的真实内容：存在公共行酉同构 V、每 u 非零 a_u 及列酉同构 U_u，使 Bu_u(phi,F)=a_u besS_u(U_u phi,V F)。实际 MIstar2 的 d.V、d.U 经 RowTie/ColNorm 正比例消去、成对共轭给复线性保范数；非零系数 cj_s(d.a(m(u))*lambda)*kappa，双线性基展开给全空间核等式。besselId_of_joins 再用同一 I、hF 的行等式与列连接 W，取 W∘U，hon 的底层 V0 原像、BuDefQ、sec_iota、besS_conc 逐步替换给最终等式。MIstar2、Tie 实际供给以及 hBR/hDIV 仍待核，不将单纯 FinXC 视为 adm13 的充分条件。

经典引用经公开检索核对：W. Banaszczyk, New bounds in some transference theorems in the geometry of numbers, Math. Ann. 296 (1993), DOI 10.1007/BF01445125；原文 DOI 与欧氏 mu·lambda1≤n/2 的文献摘要/辅助资料核对，未声称重读全篇。数域迹对偶、饱和自由商及 Haar 商积分直接引用，不重复一般理论。

### 本轮实际读取固定源码（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FinXRowOfGap.lean | 1c7c6747b39a81da1bd3ab5ecbb2cd87ccdfd3f1 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AdmissibilityClosed.lean | 6ee3b196efdad9d797f0d7051c56914fd9dc0095 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SelectionClosedOfWuDecay.lean | 55129a90ee28157b249146f297a1b55423f13110 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AdmissibleOfTransported.lean | d174013e62e8d4875bc17a1233c1b231a18e6ae8 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/FullExists.lean | 188dffd968da934eee30641dce487c41f20996f7 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/JoinSISel.lean | a22ca5761fea4f1f672a7c138abc7aa2d7cb25dc |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/JoinSI.lean | 39f4f465e1c2b7b4a4c85b8369ef25e260023aa3 |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/AdmissibleOfTransported.lean | 604f6b1ee74e0958056db3f9516deccf34f7e4ba |
| Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/KerJoinS.lean | 7cdbf400afaa3828fb518c78277ea1fd55e0948b |
| Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean | c89c0cac1fccf0ac28b4129f1d8f1ca5b689a265 |
| CompanionTheory/HarishChandraModules/KFiniteAnalyticVectors/FundamentalDomainCusps/LogBallEstimates.lean | c244649d1ae078220c44aada249ff0e6996b43d6 |
| Formalism/PeriodIntegrals/TransferenceCoverRad.lean | 5a0e7c4ffc799f38b24ed0eee2def11dbcd13dc2 |

上述为实际全文或关键段落读取；noCofiniteC、HFiniteC、VolPosC_holds 的供给另由搜索定位，不将搜索片段视为完整验收。下一轮从真正的 kernelJoin、hBR/hDIV 接合及共享实际格识别入手；不再扩展无终端回链的格理论。I 终端逻辑归约完成，II/V 条件式推进，III/IV 未整体闭合；终端 H 未无条件证明。未执行独立 Lean 内核重放、第211章依赖隔离。

编译本轮实际运行 command -v xelatex/latexmk，均为 /usr/bin 下工具，/mnt/data 无工程；git ls-remote 上游返回 Could not resolve host: github.com（128）。未取得全文工程，不能宣称编译或 PDF/log 推送成功。现有工作流及定时配置不修改。

## v0.172 — MIstar2 非零锚定、数域下降及 LinkDIVt 十字段统一接合（2026-11-25）

基线 `6ea84194be6159294f51e2a6788e3eb687f3af08`。按第548章终端反向工作单，从 v0.171 的真实 adm13 回链审查 MIstar2 的供给并向 LinkDIVt 接合。正文 [8574698](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/857469889b25e80a5b6e97bb6113455b8e5465ca)，blob `d0ea2d89bd8f88a44819b877ee2ad463b3ca3a21`，新增6876字符、原8章、149个唯一标签；新增引用及环境配对静态检查通过。不新增文件或编号章。

### 实质证明重构

- prop:mi-anchor-two-relations-708：实际 anchor_word_alt 固定 W,z,u,d,v，同一 BottomRelation 的 R、d.Rel、AnchorPairs 的非零 b0。正比例范数 U 在有限维单射故满射，取 U phi0=R⁻¹phi1。将 T0 代入 d.Rel 选 p0=p(phi0)；若 p0=0，用 (1,0) 两项系数经 BottomRelation 得 b0=0，矛盾。对任意真实 t,phi,F,F',C,b 取 (c(t)P_t,-p0)，关系传递得 c(t)P_t b0=p0 b，包含 P_t=0，不对其作除法。实际 AnchorPairs、PuNZ、BottomRelation 尚需供给，不把线性代数当成非消失。
- thm:mi-anchor-normalization-708：OpsUnit、Anchored、UnitAt 下，d.V=V、d.U(u)=U_u、d.a=p_u/(b_u c_{u,mu0})、d.zetaC=c_ut/c_{u,mu0}；非零、基元组归一化、真实有限位零赋值及 MIid 由同一 d 同时满足。实际 MiStar2AtRealisation 列运输 A=r⁻¹ R U，M=J_s e_C⁻¹ A e_C J_s，复线性且保真实列度量；经 sigma0=J_s∘embLL 及 J_s²=1 传递 UnitAt；公共 V=Tw.map(s,V0)，Anchored 系数为 J_s(p_u)、J_s(kappa r_u⁻¹ b0(u))，保留 W.Q.wdD、wU_wdD 的列覆盖。exists_conjVec、PairForm、中心平移、joint_of_famAllQ_of_servedQ 尚待供给审查。
- prop:mi-unit-field-descent-708：实际行矩阵运输给 zetaC sigma0(P)=sigma0(B)。若 zetaC 在 sigma0(K) 像内，唯一取原像并使用 UnitAt；若不在像内，任一 P≠0 会给 zetaC=sigma0(B/P)，矛盾，故所有 P,B=0，取 zeta=1 保持等式及赋值。基元组必为第一种；不声称全部复比例因子代数或为全局单位。BtVanish、L1e、PairingFactorsThroughPeriods 的实际右逆、Gram 及 SEEIso 等仍需核对；不重复 v0.171 KernelJoin。
- thm:linkdiv-ten-field-708：同一 Rk 的 DivisionKernelConstantBounds 十字段 pkg/adm2/cut/c3/hh/c2/c5/bu/rr/la 经 toT/toF 投影实际包而保持阈值。给定 DIVinN，取 C*=max(C1,C3,C2,0)，M=max(x1,xa,xo,x3,xH,x2,x5,xb,xr,xl,Rk.1,Fm.x1+1)。对所有 x≥M,i，用同一实际 P.wordFacts 与 adm2/cut/nprimeDef，依 la 和 C1≤C* 单调传递；Compl3、adm11 同样传递；hh、adm13、BuRational、RRFull 原样使用，ZeroAbove 由 Fm；Fm.h_eq、prod_gTypes 给 linkDIV_at_words 的九字段。外层 Closed 的 epsilon、K、CH 保持不变。TopShape 的 hBR 输入 bRest/cut_of_stable/rRows/oneMap/hCsz/hA2/aC2/hC5；toRows_alt 的 c3=rbCompl3、hh=r.hh(c2)、bu/rr/la 来自 r；wire_sel_alt 由 selB.Q 的实际元组全 used、基秩等式、hDivG/hDcPtG 给 wire4F_alt，Cabs=2。未将 c5 或 MIstar2 当作 pkg，也未将单个 LinkDIVt 当作 TopG。

### 本轮实际读取固定源（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/DIVRecBridgeSel.lean | 71b97c08ecfdcb6ceb1a90ddefbb43c98d40d1f3 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean | 3f791ca182db235c4a8ff582d3f038019320d5cd |
| Formalism/LocalToGlobal/IndefiniteReal/IsometricPeriodsOfUnitHypotheses.lean | e36d152ff6cfd309344c6e915b91ca1ce87dd8c8 |
| Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MiStar2OfAnchored.lean | e7842b47c630ce3c2d8f119df09b065a65abaa20 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MiStar2AtRealisation.lean | ac0535570f80974adaec046374fcc0c10d91b061 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/WireSel.lean | 2ee44cefb96bcaa4fc3bb8bf3e82f17ff3773f8e |
| Formalism/LocalToGlobal/Divisibility/RecBridgeTied.lean | 008d3f4dffea0a919e19a0606435308eb97ad6c1 |
| Formalism/LocalToGlobal/Divisibility/RecBridge.lean | 7feeab6e0483aeb44a7b36e75af04f8e8a792d94 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/IndefiniteRealisationChoice.lean | 9f48b3c9d62cb8f49d7d3787e40dcf496b3a66d9 |
| Development/AbelianVarietyTheory/Definitions/LatticeFrames/PairForm.lean | 1e1c478d101a6f0347924a6e1fb16510ee84a2c9 |
| Formalism/LocalToGlobal/IndefiniteReal/IsometricPeriodsOfHypotheses.lean | 24aed492b6b14485f38e0c72d6eb476be843f126 |

以上为全文或关键段落读取；MiStar2OfFamilies、MiStar2AtRealisationStatement 由搜索片段定位，不视为证明体全部验收。经典有限维单射满射、赋值 v_w(1)=0、域嵌入单射直接引用。I 终端逻辑归约完成，II/V 条件式推进，III/IV 未整体闭合，H 未无条件证明。下一步优先核验实际 JointCondition/PairForm/AnchorPairs 与 wire4F 的 pkg 供给，保留此前共享格/测度识别待审；不再重复阈值最大值传递。第211章证明项隔离与独立 Lean 内核重放未执行。

编译：本轮实际容器 `command -v xelatex; command -v latexmk` 返回 /usr/bin 下工具，/mnt/data 无完整工程，git ls-remote 上游 DNS 解析失败（退出128）。连接器当前仅有读取、下载、重跑既有作业等 workflow 工具，无 dispatch；不能宣称全工程编译或最新 PDF/log 推送。现有工作流及定时配置未修改。

## v0.173 — 联合周期、非零评价锚与实际除法包（2026-11-25）

基线 `57aeea6302fbcafa212d69bbce7cab77a03744c1`。按终端反向工作单，原第708章正文 [fe9ca86](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fe9ca8612fe6a74f2d2650cb469de1ae899e028e)，再精确校正 FamilyRatioCondition 参数 [4f4bc18](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4f4bc187fd9f11b2ce73f0a48093f1d565e1b477)，最终正文 blob `f5e1f733b4d0977c3c183ce9705e36a27a8e03a5`。四项证明接口及 PairForm、III/IV 共享切口；原8章、154个唯一标签，不新增文件或编号章。

- prop:unitratio-local-708：UnitRatio 的 (x/y)^N=q∈Q× 及有理素因子支持 S；σ(a)=x/y 时 a^N=q，指定 w 不含 S 中素数，局部 DVR 中 q 为单位，Nv_w(a)=0，故 v_w(a)=0。不需要非分歧，不从复模长推局部单位。
- thm:joint-link-rel-708：m=2n+2、k=n+1；LinkCommutes 给 S、r>0、s≠0；A_t=cTop(k)、B_t=cBot 均非零。U=S⁻¹、r*=r⁻¹、c_t=s A_t/B_t；FamilyRatioCondition 的 UnitRatio 精确参数 A_t/B_t、A_mu0/B_mu0，qPrime_alt(W,t) 的支持由 FamilyServedCondition 排除指定素位。LinkSurjective 给 G0，LinkDescends 给 G；p(phi0)=A_mu0 L_mu0(Uphi0,G0)/B_mu0。原两项系数关系以 alpha/B_mu0、alpha'/B_t 送 MainX，LinkVanishes 供给消失并识别底层，消去非零 B 得所有 y,v 的 d.Rel。共同 z 来自 FamilyAllConditions，hPin 原样保留；MainX 来自 seesawTransportRelations_of_familyLaws (CuspRapidDecay, HarishChandraModules)。仍需核验 FamilyAllConditions、FamilyServedCondition 与 MainX 的真实供给。
- thm:eval-anchor-nonzero-708：四项真实评价前提下 j(T)=[conj(ev_t(T))] 为共轭线性双射（L² 等价类、零核、满射）；配对用 phi=conj(j(T))，值 <j(T),PuFun(C)>。PuNZ 的实际非零列经 s_Cu、eCu、colPin、Pu_eq 与 eHH 给 P≠0；取 j(T0)=P，b0=||P||²>0。真实四项全局评价前提尚需核验，不能从 PuNZ 推出评价满射。PairForm 的公共 l：若张量非零比例不存在，则任何非零合格行经 unit_vector_rows_conjugate_alt 产生矛盾，所以全部合格行为零，统一取 l=1；不从零行推出张量比例。kappa=conj(u_S kappa_S) l≠0，保留 inner_join、seeDef、seeEval 真实运输。
- prop:wire4f-uniform-package-708：c0=c0F(Csz,Cc,CYL,Ct)，d0=2+9max(Cd,0)，ce=ceF(C,Ce,d0,c0)；Cpkg=max(0,50c0+10,60ce)，M=max(x1,x2,x3,x4,x0F(eps,Ct,Cc,CH,ce))。同一 ra,hd、hPA、hP 与 ra.pass 构造 primitivePackage；miStar 亦进入 hP，不仅 adm13。真实族参数等式将阈值送到单点，arithClause_rec 给 lam0,Sw,C1,H,dg、整除与 ArithAt；inpAt_of_alt 由 inEta3_num、RowsU、DivisionInputsWithoutNorm.ofRows、toDef、toDivInputs0R 生成同一 I 的输入，ptK_of_real_alt 经 zs/s0/s1/col、brTied_of、dcPt_move、hkap、fixedScale_tied 交 pkg_of_rowsK_alt，保留 tupTie/evTie/wuTie。未独立验收 arithClause_rec 的数值界与 hd 的逐字供给。
- III/IV 共享切口：MainConclusion.everyCharacter_of_row 的同一 Row0b h 填 OpenLiteratureStatements 第一、第三字段，第二为 recTExists；RowSrc → galoisRepresentations_of_thetaLift(tLiftK) → galoisLocalGlobalStrong_of_geometry_lift(geoOne_holds,tLiftK)。VwinOfRow → automorphic_window_of_inputs(OpenImageCondition.mk h,baseChangeN,h)。因此优先验收 geoOne、tLiftK、局部全局相容，不将 II/V 的条件式进展计作 III/IV 完成。

### 实际读取固定上游（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Wire4F.lean | 4c6a6c9aad66a5ee0f891a61eeaccd6e2102e469 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/JointOfFamAllQ.lean | 44f4291ace78e4c83245a488b4086d89aa6b3e89 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AnchorPairs.lean | 2ce154cfb773de5a8b901f23365ae5b2f7e35264 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RelOfLinks.lean | af6ab2da05a81d542fae504577480e4efcdb2172 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PairForm.lean | a391db722eade630cf8fc3198c6674dbf2fa5aee |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PtKOfReal.lean | 5d066abf4739477ad6edb478b5451e5742a8e228 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/InpAtOf.lean | 409c1c538dbd31ca9cd8ed0aa0b604c16aac0fdc |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FamAllQ.lean | 5e329096f1be5d8c25440e70f36f0f3799310f0c |
| Development/AbelianVarietyTheory/Definitions/LatticeFrames/UnitRatio.lean | 220b0ce44e9dda7a1238d2b81e9bc587492beae1 |
| Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ValuationEqZeroOfRootOfSUnitRatio.lean | d541a8b3a5d04949578e0c777a522c05923351c8 |
| Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/TranslatedEvaluationRowsConjLinearBijection.lean | 517824c5711cec2ed4ad7e6506a8d80ba8142780 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean | f769999ac5e49241993e5efbf81e4d2cded18acd |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GaloisRepresentationsOfThetaLift.lean | 869a5e68fcff90c1ee29a6dae75594ed8a59ada9 |
| Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean | ee340012ab19713a8acfecf8adc6a331cbc2f1a4 |
| Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 |

全文或关键段落实际读取；PairingL2.lean 路径404，已改读实际 PairForm.lean，不计入读取。经典局部 DVR 赋值、有限维线性代数、Hilbert 内积正性直接引用。下一轮优先验收 Row0b 的 geoOne/tLiftK 与 FamilyAllConditions 的真实来源，而非继续重复接合；arithClause_rec 与 hd 先在原稿定位已有数值证明。I 仅逻辑归约，II--V 未整体闭合，终端 H 未由本稿无条件证明；未执行独立 Lean 内核重放、第211章证明项隔离。

编译本轮实际容器检测：/usr/bin/xelatex、/usr/bin/latexmk 存在，/mnt/data 无工程；git ls-remote 上游 DNS 解析失败（退出128）。未取得全文工程，未编译 PDF/log，未宣称推送编译产物；工作流与定时配置未修改。

## v0.174 — III/IV 共享 Row0b：几何对应、Theta 非消失与稳定范围（2026-11-25）

基线 `673fdb239f3a15a20a5fd48d356180eef67921e3`。依第548章反向工作单，主动将主工作从第708章切回 III/IV 的共享瓶颈。在已有 chapters/541_548_arithmetic_counts_simultaneous_window.tex 回填四项证明接口与实际 GeoOne/Row 调用。正文 [524d10a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/524d10a7c04832c527303c6ecbe35fad5cc2ce59)，blob `102b6c84c42a37f6e27f7eea7e1310f5f0757495`，新增8062字符，原8个编号章、67个唯一标签；新增环境配对及引用静态检查通过。不新增文件/编号章。

- prop:lefschetz-clopen-548：在真实整概形 holomorphic Lefschetz 对应公式及 Pull/Trace 运输下，Z=coprod Z_j、Y_jk=c1^-1 Z_j∩c2^-1 Z_k；上同调有限直和，迹只取对角块，Y_jj 再分开闭整分支；固定点仅落在对角块且不交，切向矩阵相似，分子 [T^a]det(1+TA)=tr(wedge^a A) 保重数，得到一般不连通版本。直接引用经典正则概形开闭分解、相干上同调有限维和块迹。整版本实际使用有限投影覆盖、零纤维、函数域、正则参数与 Cech 差分的同构、exists_chart_lift_of_finite_cover；原 holomorphic 对应公式及实际 hodgeTrace、IsTan 的归一和外部文献尚未完整核验，不能用拓扑 Lefschetz 数替代。
- GeoOne 调用：geoOne_of_parts(Steps,KSAll,PlanEx)→packEx_of→geoOne_of；KSAll 六项 stdEx,kSEx,kSNice,ksGood,ksCong,ksHodge(hW,FixK)，Steps 十七项 rep/es/crys/jump/phi/cut/twES/twCrys/twJ/twPhi/phiOf/card/jumpsOf/rich/char/ss/cont。Pack.rep 的同一 dd,rho 及代数角色扭曲，Satake 多重集逆因子再乘回，Hodge 跳跃 j+P.m(tau) 经 -P.m(tau) 移位还原，保留真实 OverPl 与 sigma_tau。geoOne_of 三项输出分别使用基本包、远离 l 包及 l 上的两个包，不能假定它们已经是同一个最终 Row 表示；SeedFinOdd/极限接合仍需验收。
- thm:theta-absne-548：真实 AbsNe，f 可积，H 正有限测度，K 有限；Fubini 得内积分 1_H κ s c0；由 H 正测度选可积切片并除以 κ≠0 得 sc0 可积（不预设）。K 内 s=1,c0=r>0，K 外 |c0|≤r,|s|≤w 且 ∫K^c w<μC(K)，反三角不等式给 ∫f=μB(H)κ∫sc0≠0。复用 Fubini 与积分范数界。TPGNonVan 以真实 gInf×gAt(S)×gOff(S)、水平固定邻域 N、S⊃S0∪R、bump/vacuum 同一 phi_f、Datum 的 coef(1)≠0、Schur 的 κ≠0、矩阵系数 r=mc(1)>0、严格高度尾界代入；Rallis 的零提升推出零积分与之矛盾。Rallis/Tail/Datum/SchurStep 及真实 Haar 分解、紧开水平仍需核验。
- prop:tlift-stable-range-548：真实 tLift_of_k 先固定 E,B,X,n，由 HgtEx,HgtFst 取 t0，N>2t0，d0=max(N,2n)；对所有 d≥d0 同时 d≥2n,d/2>t0，与之后的 W、角色、权重、U 无关。pairEx/BrEx→RealPair 的非零 f0,phi 和权重→NonVan 的同一 phi_f→LiftAut 的非零 Theta→ProjEx 的同一 U',pr→ReadLift 的实位权重与每个 split place 的 LocPair，得到实际 IsLift；不为每个素位另选 U'。列出 Tools_k 十四项及真实 swFull/cpt/lie2 调用，未宣称这些已无条件供给。
- prop:row-weight-multiset-548：固定 a、c=(a−1)/2、Z_tau=infChar，实际代数性 c−z∈Z，极化 Z_bartau={2c−wt−z} 给 HT_tau={c−z} 与 HT_bartau={wt−j}（保重数），对应 exists_weights；不替代实际 Hodge 跳跃发生及晶体性。Row0 由同一 CoreAll 的 Weak 及 r，away/above 的 Tor/mono0 与 tame/squarefree 等分支、球形 crys/dR 接合。
- 反向共同瓶颈：Development 先 SeedFinOdd(geoOne)、CongFinOdd(wtLacEx)，limFinOdd_of，toCoreK(up,congPhi_holds,descOffT,lim)，coreAll_of_core；rest 使用同一 CoreAll 的 spherical unlinked compatibility 与 Iwahori compatibility，最后 Row0.row0b。VWin 必须使用同一个 Row0b；本轮未验收这些底层表示存在、同余极限和局部相容性。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean | 4d4d9506494734f28fce7d39bac1a50650ecf148 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/WeightOneGeometricRealization.lean | 4af6c909184001b272f7bfc504eac4606dcda763 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/GeometricRealizationOfWeightOne.lean | a3966183e2d20f54fc7109a14dcf14979d89d8e1 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/GeoOneOfParts.lean | 3954be7d48aae14c9c362152bdb3fffdb968fa05 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/MapInvMul.lean | 5f0b07b831bbe8bf0dea7ce8a5e7378a28614f0b |
| Development/AbelianVarietyTheory/Proofs/SatakeParameters/LefschetzFixedPointFiniteEtaleCorrespondence.lean | aac9adb87289e23b0695ccf0307535f9a9f91713 |
| Development/AutomorphicArithmetic/Foundations/EtaleClopenDescent/LefschetzFixedPointFiniteEtaleCorrespondence.lean | e8dda5d174faa367dd7e786b98a5a68308efc83d |
| Development/AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleCorrespondence.lean | 5e48d68bd19325dec671134153387ad2e5a2f274 |
| Development/AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleIntegral.lean | 9667312963099c67e466867e2db55d65d9bd853c |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TLiftK.lean | e9101ee7d8551561a1d6ca3b18fdcfe84dbfc713 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/HalfIndexLattices/TLiftK.lean | 4b36fc43e988270944cef2fc1b5e9ee1493fc275 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TPGHolds.lean | c621b46b313d554ed00af05fb0ab8eb4c5050c60 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/GalTPDefs.lean | 42831f56b9baacfaca0cde1207a1337882556e4c |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TPGNonVan.lean | b2582efa4d9f75ff74c839246fb385a6e20a2e28 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/BlockDeterminants/AbsNe.lean | c04ecf97717ee43cc5c397098c2f425df93548fa |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/SchurStep.lean | 8941c842b256473c103e2d04ef94e902534ed4b5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/OfStar.lean | a4f73c68cdc1d7641f53b5342d12b7723df77f57 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/InertCharpoly/GaloisLocalGlobalOfLocalGlobalCompatibility.lean | eebd76fca5538c7a0156cf330cedd4b663b0d70a |

以上实际读取全文或关键段落，TPGTop 与 seedFinOdd_of_geoOne 仅搜索定位，下轮读实际证明。下一轮优先 seedFinOdd、limFinOdd、toCoreK 的表示同余及极限（III/IV 共用），并审查 Rallis/Tail 与几何 Steps 真实引用，停止无回链旁支。I 仅逻辑归约完成；II--V 未整体闭合，H 尚未由中文稿无条件证明；第211章隔离与独立 Lean 内核重放未执行。

编译本轮实际容器 `command -v xelatex; command -v latexmk; ls -la /mnt/data; git ls-remote`：两工具在 /usr/bin，/mnt/data 无工程，GitHub DNS 解析失败，退出128。未完成全工程编译或 PDF/log 推送，工作流及定时配置未修改。

## v0.175 — III/IV 共享 Row0b：统一多项式逼近与半单迹极限（2026-11-25）

基线 `748566a912876815f499b6616d380e7a5d77c9c6`。承接第548章 v0.174，实际读取 SeedFinOdd、CongFinOdd、LimFinOdd、toCoreK、CoreAll 直接调用；在原 chapters/541_548_arithmetic_counts_simultaneous_window.tex 回填四项证明与对象清单。正文 [29ace26](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/29ace2639569b7f0fa7644095e24ebed9526dbab)，blob `1cfdddff6a1112c7f3a0328a032db405556e3eff`，新增8804字符、原8编号章、72个唯一标签，新增引用及环境配对静态检查通过。无新增文件、无新增编号章。

- prop:polyapprox-cut-trans-548：真实 PolyApprox 先取同一有限 F,c 再对所有整数系数 P；用 PQ 与 c_z Q(z)/Q(eta) 截除 Q=0 的项，误差先取 eps|Q(eta)|；两层逼近按 M=sum|c|、delta=eps/(2(M+1)) 合并系数，误差≤eps。真实 CongUWG 的共同水平 K'、三类坐标 J/W×Z/Z、Q=prod X_z、GenAt 非零、combine/restrict 传递；CongUW4 以 Z∪W 同时强制，不另选表示。toPolyX、denseGen、frameW、WtLacEx/StepSt、有限系数域 finU 供给仍待验收。
- thm:trace-limit-filter-548：对每个 g，用 x^-1(U)∩∩_{i∈F}D_i 生成非平凡滤子；有限交的像稠密、连续迹逼近给 theta 的 Cauchy 滤子；只使用有限扩张 L 完备，不错误假设代数闭包完备。极限 t∈L，保持每组原 F,c 的统一误差；一般多项式按有限变量重命名及有限乘积滤子取极限，闭球保持误差。不由逐点迹逼近直接断言乘积逼近。任意实际子族 A 的 PolyApprox 保持且共同 D 上 t(x(j))=theta(j)。
- prop:trace-semismpl-kernel-548：共同消失的整数多项式传给 t，应用 X_1−a、X_gh−X_hg、递归交替迹恒等式 F_(a+1) 得 IsPsChar。直接引用 Taylor--Procesi 特征零代数闭域的伪特征恢复（Taylor 1991 Duke Math. J. 63, Thm 1，公开文献与 Kisin 讲义核对结论，未声称重读原文全篇）。半单像代数由 Artin--Wedderburn 为矩阵块积，正整数重数保证迹配对非退化；有限组 tr r(gh_j) 的线性组合恢复矩阵元，连续；共同核由 tr((r(s)−1)r(g))=0 推出 r(s)=1。不得删去半单性。
- prop:joint-phi-trace-548：J⊔J' 上同一组逼近，M=1+sum_{n≤N}|u_n|，用 eps/M 同时给全群迹与有限 n 的 S_n=u_n theta'(p(n))；重复表示系数合并。实际 p(n)=(w,−deg(sigma)n)，u_n=ι^-1(c_{w}(w,−deg(sigma)n))^-1；algSat=q_w^((a−1)/2)b，phiSum 的负指数与重数保留，不能将有限 N 换成全 n 一致有界。
- SeedFinOdd 实际：空附加素集，GapLac 得 LacWtAt，SameOr 在两共轭素位中选适合 SameK 者，保持 Apart；DivAll 仅在 v' 选同一个秩 a 的 r，其他几何包经 hr 供给 FrobEig/CrysAt/JumpsOcc/PhiAt。DivAll 九项及 divOne 的真实供给未验收。
- LimFinOdd：实际有限非球形分裂 S、FrobOpsIdx 的 J,x、目标 theta、Z_s(Y) 与 W_s(Y)、Good 索引 i=(Y,U',theta')、rho_i=rr(Y,U')、D_i；有限交稠密由共同 V_i 与有限坏集、dense_frob_usable_off、FrobOpsIdx 覆盖及逆元规范供给，非普通 Chebotarev 直接替代。空 Y 的有理算子有限域 L；固定 w 用 Y={w} 子族，远离 l 的惯性核及 FrobEig、l 上的 crysDRU/closedAtL、联合 phi 幂和。局部闭性独立待验。
- CoreAll：toCore 从 LimOdd、ClosedPhi、LimU、joinU、TwoUpOK/subtractQ、joinGL/DescOffT、joinUp、joinEnd；Core→.good→.all 的 unr/dR/crys/phi 四字段。ex_all_of_good 用 CMBasePatch.main 的共同 rho、余有限例外，从无限好二次 CM 扩张中为指定 w 取局部分裂且限制同构者；其余局部桥和 WDRel 仍须供给。非单一扩张自动给所有素位相容。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/MainFin.lean | b023ec56003f657cfae4d37daf01914aa4302922 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/SeedFinOddOf.lean | 085613b42b9d49c8b79aae4a4ebbaec019b9a9fd |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/DivisionOneGeometricRepresentation.lean | 823c43d3c01c34a5692d11efe3420f118695f4e5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CongruenceOddLevel/CongFinOddOfLvLac.lean | 9221b34460b1ebb347eb6019c3f63ac0cd714079 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CongruenceOddLevel/NotApartOfOverPair.lean | 1bd4938fc0cc75b7d0b22d587485ec57e6bc4e51 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TraceLimits/LimFinOddOf.lean | 3268147bfbbcac7babd43aa92da8ddf577e029db |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TraceLimits/ExistsTraceLimit.lean | 2b634d251aabf0cdbcc1b52d9dc41005a8162ed0 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TraceLimits/SlopeTestRemainingChoices.lean | 709d007934185d014558a3c6b4ccd7edd219e8f0 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SeparatingAlgebras/Combine.lean | 87f364f2dc1d5ea7f76521dbab6c0e01d6027cfe |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineDescent/ToCoreK.lean | e4235a62a4bce78539c94be995d8f5a0ff59fac3 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineDescent/LimOddOfLimFinOdd.lean | e4aaa0fc9f7a97c792916cf6346e3fd624fa3268 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineInputs/CoreAllOfRowStarCore.lean | a4054e96f51401b00acb7a5443040abdc94fa549 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineInputs/CoreAllOfRowStarCoreInp.lean | 894cd3878a45a90662e07a57502169d65829ca79 |
| Development/AbelianVarietyTheory/Definitions/GaloisGeometry/PolyApproxZeroPadic.lean | 79e89a77b5bf809bd5e1bdf6bac0d9c0f5ee0150 |
| Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/IsPsCharOne.lean | f9b876d6a0c8ee447c67fbd79f300150dbbadde0 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsLimitRep.lean | 1fdc3fb79b4aa724e4933ecea29c6304e46d027b |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsPseudoCharacterOfApproximatedByTracesStatement.lean | a08974f7bbf780fe823311f645cbfa5ff03187b5 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsPseudoCharacterOfApproximatedByTraces.lean | 32187a8b89d2e69dfd9d2a9bdceb6a6e840a8fc4 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LinApproxOfPolyApproxTrc.lean | cbb4e927dcf35e562199039217debbe7053e55e7 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/KerOfLinApprox.lean | 40a9bf5ed3d1853a53a3ae77e4810aff0a487f74 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ContinuousOfContinuousTrace.lean | bbea9fb0b64e0485042fbb0f53b795ccf6c7755d |

实际全文或关键段落读取。经典伪特征恢复、Artin--Wedderburn、有限扩张完备性直接引用。下一轮优先实际 DivAll 的降维、CongFinOdd 的 toPolyX 与 StepSt、ClosedPhi/closedAtL；复用本轮统一逼近，不重复其一般理论。I 仅逻辑归约完成，II--V 未整体闭合，H 未由中文稿无条件证明；未做独立 Lean 重放及第211章证明项隔离。

编译本轮实际容器 `command -v xelatex; command -v latexmk; ls -la /mnt/data; timeout 8 git ls-remote ...`：两工具存在，/mnt/data 无工程，GitHub DNS 失败退出128。未完成全工程编译或 PDF/log 推送；工作流、原定时配置未改。

## v0.176 — DivAll 几何降维谱判定、ClosedAtL 与 ClosedPhi（2026-11-25）

基线 `3faf42743ad4723d700ff06fecc88ed6e1dcc8f4`。承接第548章 v0.175，原 chapters/541_548_arithmetic_counts_simultaneous_window.tex 回填六项证明及非标准结构切口。正文 [ff89b62](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ff89b627b391e4fc118bf8e7d998274906637695)，blob `8a26a13248ad91be47976c0ef3cff9f56a096d93`，新增7705字符，原8编号章、79个唯一标签；不新增文件或编号章。

- prop:div-lie-specialize-548：在有限矩阵及特征值变量的环中取原 K' 点求值核 I，素理想；全部非空不交 A,B 的 IsLac 线性式之积 G 不在 radical I。直接引用 Hilbert 零点定理，取 K 点使 I 全部关系保持且 G≠0。单位处方向导数及特征多项式根关系均属于 I，保持真实 InLieZar 与 IsLac。不是仅要求谱互异，亦不是任意 K' 结构下降。
- prop:div-minpoly-closed-548：I,M,…,M^n 的矩阵元列相关由全 (n+1) 阶子式为零刻画，矩阵元连续及 Hausdorff 给闭性，故稠密子集的最小多项式次数上界传递至全群。任意选取的 P(s) 不要求连续。
- thm:div-spectrum-pin-548：首一 a 次 Q 湮灭 a 阶 M，若 charpoly 可分则根互异且次数相同，得到相等；若 GenericMul 型根多重集唯一乘积及 det M 给定，则根支撑、大小和乘积共同确定 charpoly，允许重根和非对角化。反例 M=I_2,Q=(T−1)(T−2) 表明仅有湮灭性与次数不足。
- DivWCoreLac 实际结构：PDivSet 的 SenWLac/LacBridge 供给 X 与 IsLac，稠密湮灭 P 及 det 角色。GoalHolds 的十三个 intersectionNumber_baseChange 声明实际类型为 SpecLie/DegAll/Struct/Key/BigCorner/Semis/MatrixUnits2/Rep/DenseAlg/FinSub/FinDense/FinPoly/FinEmbed，并非经典交数基变换。核对 FinSpecLie、FinKey、FinDegAll、FinFinPoly、FinFinEmbed 及真实 plus_of。前两项已有短证；Struct/Key/BigCorner/Rep 等非标准结构尚待验收。后半段用谱判定与稠密连续延拓；FinEmbed 的 sum T'_j T_j=1 给堆叠交织矩阵满秩，输出 Covers，不从 Inside 直接推出 Covers。
- prop:div-unique-common-548：同一 E,l,iota,a,d,U,psi 的两个实际 IsDivRep，合并有限坏集及两个开稠密集，DenseUs 与逆元同胚给稠密相同谱。连续迹及经典 Brauer–Nesbitt 得同构，常数项两个 (-1)^a 相消及 DetFrob 得全群 det=psi。PDivOne 先由 VBase/ESAt、DetFrob 给 DivSet 输入，再通过 Inside 传惯性核与湮灭；DivAll 以同构唯一性将任意包的 Inside/Covers 传至同一个 r，供给 FrobEig、PhiSeed、JumpCondition/SubLoc。未独立构造 r；不从全局半单性推局部半单性。
- prop:hodge-power-sums-548：特征零、z 非单位根，幂和 m=0 确定大小 a，Newton 恒等式 m=1,…,a 确定根多重集，整数指数单射恢复全部 Hodge 重数。ClosedAtL 的真实 jl、jE、J'(tau)=J(tau jE)、cover_exists/pull、有限域模型及任意 LL' 扩域，保留每个诱导嵌入；ClosedOfCover 的有界跳跃、BK 层 frame 与极限格 F0、reads、晶体性及有界交织误差 Bd*l^(-n)、trace_pow_eq_along_latticeTowerCover 仍是待验收的实际输入，不能以幂和短证替代。
- prop:closedphi-powtr-548：三角化给 phiSum(W,sigma,n)=tr W(sigma^n)，包括 n=0、保重数；固定 n 用 JointApprox 的同一系数取 j=n 的误差，经原族晶体⇒半稳定及真实 ClosedTr 得目标等式。ClosedTr 的 CoverJ/FrEx/OpEx2/FixOf/Tie2/TrLim 以及有符号次数正负部分构造保留，尚未无条件验收。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PhiOfDivOf.lean | db82432f63ea9e9c968346b2718ba06056d239bd |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivOne.lean | 0be4cbe9c162097c380c15ca11c823e62890c4e5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivUniq.lean | 62c8f40c12e553ac59ee3934426061e5c32d6b37 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PRootPin.lean | 28ed93016c22e3465ff12e6dc85bd8d1696b4107 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivSet.lean | 31288fb6aa956a7f1b0564c455429cbd647a4bd5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivDet.lean | e35fa00dddb06f2920f7cae48e4acca230029417 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PGenPin.lean | a044a35750c4da3fe98ef9fda66c501460a90130 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiHolds.lean | ceb6d1b66e94ecd6d8e2522b1c7daa55d079fa34 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiOfClosedTr.lean | 2108ef705af4162e5c4b7bd1e246e51892cdb27d |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/PowTrHolds.lean | 6ab5afb9ddf23fba21beee0bec80323aa48b15eb |
| Development/AbelianVarietyTheory/Proofs/SatakeParameters/ClosedAtL.lean | e753f7049a19140753f09ed6a428852c55c8ae63 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ClosedOfCover.lean | 75f051622de0fdbd68c7fd282ebc5073aa53c3d4 |
| Development/WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/DivWCoreLacUseType.lean | a0a538d990d60e10576c051524f821aa2c276eb6 |
| Development/EtaleCohomology/DivisorCycles/GoalHolds.lean | b4a50ae76f688137880567e8d829c7c469b2b8d7 |
| Development/EtaleCohomology/DivisorCycles/Imports.lean | 85178adf6b9ae6a3faa0579ac11762ad78d11e5e |
| Development/EtaleCohomology/DivisorCycles/DivPlus.lean | 53039694fe762dba92ed71151596bec89434e13a |
| Development/EtaleCohomology/DivisorCycles/FinSpecLie.lean | 960f70160227139fe0fb30b5dc9b71bfba1c0b0b |
| Development/EtaleCohomology/DivisorCycles/FinKey.lean | 75adcf271757c1e930a795b4e47abc38a6c8ad29 |
| Development/EtaleCohomology/DivisorCycles/FinFinEmbed.lean | ec56c49abb7102da7d8b06d7ec0aeb5967f58770 |
| Development/EtaleCohomology/DivisorCycles/SpecLiePf.lean | 2acda69b83f1e34a44f1858bc5e2a42872135ca0 |
| Development/EtaleCohomology/DivisorCycles/FinDegAll.lean | 2b0371c072166f1ca13a0e529189f6eb5d50201e |
| Development/EtaleCohomology/DivisorCycles/SpecPtPf.lean | b1321429f0da984cf66c46a61ec2a2f1a57e816d |
| Development/EtaleCohomology/DivisorCycles/FinFinPoly.lean | bfe814fcbe7b493940024eae6a1ab45f0c86df2c |

以上 23 个文件实际读取全文或关键段落。下一轮优先 Struct/Key 的真实结构论证、BK 极限格与 ClosedTr 算子，优先排查可能的错误或循环依赖，不重复本节经典代数。I 仅逻辑归约完成，II--V 尚未整体闭合，H 未由中文稿无条件证明。独立 Lean 内核重放、第211章证明项隔离未执行。

编译：本轮实际容器检测 /usr/bin/xelatex、/usr/bin/latexmk 存在，/mnt/data 无工程，git ls-remote 本仓库 DNS 失败退出128。没有完成全工程 PDF/log 编译或推送。未修改现有工作流及原定时配置。

## v0.177 — DivWCoreLac 代数降维整体候选短证（2026-11-25）

基线 `f4165e0af40240a0b501697a107cc63b4029f65b`。承接 v0.176，原第548章正文 [5ffb88f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5ffb88fb8d52bafd625ffed8f030b58f0752e3a2)，blob `42f52ad3c9944bde68b9da226e744b4648b9b155`，新增9033字符、原8编号章、84个唯一标签。不新增文件或编号章。此次不是继续拆出外围引理，而是给 DivWCoreLac 的十三项结构输入提供统一的候选传统证明。

- lem:divcore-tangent-548：H 为 rho(Gamma) 在 GL 中的 Zariski 闭包，有限指标 U 的代数闭包含 H^circ，Lie 相同。对 Y 属 Lie，右方向导子 D_Y 保持 U 的消失理想，故 f(exp(tY)) 的所有系数均为零；不依赖解析指数收敛。次数子式条件施于 exp(tY)，仿射变换 (exp(tY)-I)/t 保持次数，取常数项得 minpoly(Y) 次数≤n。对应 TanIndex/TanField/ExpVan/TanDeg。
- thm:divcore-struct-548：X 有 n 个互异特征值且最小多项式次数≤n，Lagrange 投影 p_i 非零、正交且和为 I。IsLac 保证非零有序差 e_i-e_j 互异，ad X 插值提取非对角块。对与 p_i 交换的 Lie 元素 Y，选一般非零 s 使 X+sY 的各块谱不交；最小多项式次数为各块次数之和且≤n，故每块次数1，Y 的对角块为标量。对角标量/非对角 Lie 条件的矩阵集合为单位代数（中间块乘积用交换子、反向为零；对角项用块对角交换子），故 A=K<Lie H> 满足 Corner 与 hOff。A 正规化、保持 rho 不变空间；rad A=J，JV 不变，rho 半单给补空间 W，Keeps 使 JW=0，JV=J²V，幂零推出 J=0。替代 Struct 的各部分，不把 rho 半单直接当作任意子代数半单。
- thm:divcore-key-548：A 的 Artin–Wedderburn 分解，p_i 与 q_i=R⁻¹p_iR 为完整原始幂等元系；在同一简单块匹配，若 p_i,q_i 同块则优先固定 i，得 v p_j=q_pi(j)v。v=uD，u 为块内初等转移积，D 对角可逆，E_ij∈Lie 且平方零，故 I+cE_ij 属任意有限指标 U 的代数闭包。x=Ru 置换 p_j。对每两个不同循环 O,O'，公共特征值迫使 (prod_O tau)^|O'|=b(prod_O' tau)^|O|，b 取有限个非零谱比；在形式点 tau_j=exp(se_j) 上，常数项与一次项及 IsLac 排除这些禁式。零点特化给同一真实 K 点，t_tau 属 U 的闭包且跨循环谱不交。每个循环 O 从 y^|O| 的非零特征向量得到长度 |O| 的循环子空间，根 T^|O|−gamma 互异，故 y=Rut_tau 至少 n 个不同特征值；次数≤n 给恰 n 个且可对角化。固定循环单块为标量；若 p_i aR p_i≠0，则 p_i,q_i 同块，pi(i)=i，推出 p_iR=p_i w，w=c_i t_tau⁻¹u⁻¹∈A。得到 Key 两项，非仅简单谱。
- thm:divcore-rank-reduction-548：Rcal=span{a rho(g)} 为正规化、Keeps 的单位代数；Key 的 p_iR=p_iw 及 R⁻¹aR∈A 给 p_i Rcal p_i=Kp_i；同一 Jacobson 根论证给半单。Wedderburn 块大小 k_b 之和 n，取每简单标准模一次 W，原忠实模 V 各块重复 m_b≥1，故 Inside W→V、Covers V→W^⊕k，且可构造相互交织投影/嵌入 sum T'_j T_j=I。r(g)=B0 rho(g) A0 连续且半单，W/V 的最小多项式与谱支撑一致。判别式 F(M)=disc(B0 M A0)，H⊂Rcal；U=rho^-1(H^circ) 的 GL 内闭包为 H^circ，Key 给每个分支有 F≠0。若非空开 O 上 F=0，紧性有限左平移覆盖 Gamma，H 为有限个 rho(g_j) Zcl(rho(O)) 并；不可约分支必落入其中一个，故 Zcl(rho(O)) 包含一个完整分支，矛盾。得到可分谱开稠密，不假设原拓扑群全不连通。S 与可分开稠密集合相交，前节谱判定与连续性给 det r=psi，ProdGen 再给特征多项式完整识别；全部输出同一 r。
- 纸面候选验收：本节覆盖真实 DivWCoreLac 代数核心，仍须独立复核矩阵 Zcl 与 GL 闭包、零维及全部形式输出的逐项映射，未做 Lean 内核重放。即使 hcore 可验收，SenWLac/LacBridge、实际 VBase、DenseUs/DetFrob、ClosedAtL/ClosedTr、同余与 CoreAll 仍独立待证。I 仅逻辑归约完成，II--V 未整体闭合，终端 H 未由中文稿无条件证明。

### 固定上游实际读取（相对于 src/Development/EtaleCohomology/DivisorCycles）

| 路径 | blob |
|---|---|
| FinStruct.lean | 7efdf845e1c42391422c803297f7e7dde3f8b807 |
| FinBigCorner.lean | dc12a4cd88624c9a44ddf54b5e02314f4c7883c8 |
| FinRep.lean | 855be8ee3e0998345c52229278eb21807c2385a7 |
| FinDenseAlg.lean | fd5fe30769ebce36e4c3f2eb32f9434a5d225595 |
| FinFinDense.lean | 2f2fa1e9d692d7850229924808f314c5a68fbca2 |
| StructPf.lean | 129eee362975b8626b55676f1aba0e3c5a55e3d0 |
| BigCorner2.lean | 90098d27859ec3f30ecd1048062906c9d63be299 |
| MinCongr.lean | 329984ed48db7b389ad9f384b7b86f84a86990d7 |
| GradePf.lean | c9ca674a8076053c01b6ffcc3d526b7a47215d5e |
| DiagScalar2.lean | 96d11bfc8656ffb79cc83a73bab923eaf822fb7c |
| AlgStruct2.lean | f8037a09b5e79331c2a251608519b8845e80ac0b |
| ProjPf.lean | a07167d1218e6d187beacd0c07bd9ff0cfb72686 |
| TangentDegree.lean | 1a9e1e7b3bf6ce3e07aa6351779d4ed00ea78c02 |
| SemisPf.lean | fbdfe0ad3abe7b5c8f3f2e309c7e8e2ce82020c8 |
| FinEmbedPf.lean | 0627495368c34fd2d40df1deebf7ba8271cbf105 |
| FinDensePf.lean | a40332dd07e0abb89f6880bf4f1048a2888d3c7f |
| SumMulSum.lean | fb424fd9014531d2041e7b7e183c29a1dfa40c63 |
| CycleCount.lean | 24bc2b1f067a9c7c8af429d608e4e39d0a1fe53d |
| DenseAlg2.lean | 6edb4859812e26ff4285325153b11d8cd1c1d5a8 |
| TorusPtPf.lean | fced475f74647176733ffa360e5a8fa5d7e740ea |
| GenSpecProof.lean | 6e5037d6c5973ab989822da801bf481aad1f7262 |
| CycleCount2.lean | 124215d882766923c99dcc76b6cc3765e5af49ad |
| OpenCosetPf.lean | 8dfbc1b73ab1ac2af7a907d177d6d2ee6377afdd |

23 个文件全文或关键段落实际读取；KeyPf.lean 路径 404，改由 SumMulSum.lean 读取实际 Key_of，不计失败路径。经典引用：Humphreys, Linear Algebraic Groups (1975)；Artin–Wedderburn、Jacobson 根幂零及初等矩阵生成。公开检索核对一般半单代数分解，未声称完整阅读专著。下一步先严格审查本候选证明，再处理 SenWLac 的实际 Lie 谱供给及 BK/ClosedTr，不重复已证明的代数分解。未执行第211章证明项隔离。

编译：本轮实际 command -v xelatex/latexmk 为 /usr/bin 下工具，/mnt/data 无工程，git ls-remote 本仓库 DNS 失败（退出128）。未完成全工程编译或 PDF/log 推送，未修改现有工作流及定时配置。

## v0.178 — 降维输出复核、疏离 Hodge 跳跃与 SenWLac（2026-11-25）

基线 `f2e874a7c8b49bfca410bf8e56fc1f0ea495c258`。原第541–548章正文 [c7c16b1](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c7c16b1b243f93c337260788b51400e945de6c45)，blob `4b87a1ed2852ca29d58fae9daa6577f37cd9a673`，新增8261字符，原8章、90个唯一标签；无新增文件或编号章。继续第III/IV共享 Row0b 的真实依赖，不重复扩写一般代数。

- v0.177 独立纸面复核：与 DivWCoreLacUseType.lean 的 DivWCoreLac 精确十一字段逐项对应（连续矩阵元、IsSSMat、Inside、Covers、全群 charpoly 湮灭、S 上 P 湮灭、det、可分开/稠密、可分谱等式、ProdGen 谱等式）。Covers 堆叠块副本投影 T_j，按 (i,j) 重排为 r⊗I_k；零维 N=n=0 时 P=1、psi=1、charpoly=1 可分，N>0,n=0 矛盾。矩阵闭包与 GL 内闭包通过主开集 det≠0 识别；单位处局部化导数等同分子导数；Key 的 u,tau 可逆。判别式的紧群有限平移覆盖不需额外 profinite 假设。未发现该纸面证明的新反例；不宣称独立 Lean 重放或外部评审已经完成，也不将 LacNil/LacUse/其他版本标为已证。
- prop:gap-lac-rich-548：源 GapJ 的相邻条件 j_(i+1)−j0>a(j_i−j0)，给任意 x<y 的 a(x−j0)<y−j0。对不交非空 A,B，最大元 m 属 A 时，|A|sum_B(b−j0)<|B|(m−j0)≤|B|sum_A(x−j0)，消移位即平均值分离；Finset 有序枚举保持不交、和、基数，从 Q 注入特征零域。保留原 J0.card=a 与支撑包含，不能对任意带重数 J 仅凭 GapJ 推互异。
- RichOf 实际桥：LacWtAt 的 tau_c,OverPl,lambda；tau0=iota⁻¹tau_c，延拓 j:Omega→Qbar_l，估值环 A={|j(x)|≤1}。整元范数≤1，若 x∉v 却范数<1，用 yx+i=1 (i∈v) 与超度量矛盾。真实 exists_locPrime_tied/exists_bridge 供给 Bw.j=j、Induces、IsPlaceOver，tau0 的诱导嵌入是恒等；同一个 wtJumps(lambda) 经 JumpsOcc 取得 J' 及 IsJumpsAt，card_wtJumps 与 LacWtAt 给 HTRichEx。仍保留实际局部桥、JumpsOcc 的几何供给。
- prop:jump-card-model-548：在源局部模型识别为经典 de Rham 比较后，K_w⊗L=prod L，各嵌入分量秩 N，穷尽分离过滤的有限重数差望远镜求和=N。共同有限系数域内模型相同、诱导嵌入唯一、逐坐标展开保留固定向量、嵌入本征及过滤方程，跳跃重数不变。不能从单一总维数等式直接推出每嵌入秩 N。
- lem:tate-weight-rref-548：有限系数空间 L 在 T_g(a)_i=chi(g)^w_i g(a_i) 下稳定，唯一行最简形基的第 j 行主元 i_j，T_g 后按主元缩放仍为同一行最简形；g(v_ji)=chi(g)^(w_ij−w_i)v_ji。Tate–Sen 非零扭曲不变量为零，故每行仅支撑一个权重，权重投影稳定。引用 Brinon–Conrad, CMI Summer School Notes on p-adic Hodge Theory, Thm 2.2.7（公开搜索返回定理内容；未声称阅读全书）；cyclotomic 非零幂在惯性上无限像。
- thm:ht-cochar-vanishing-548：q(Y)=f(YP⁻¹)，固定有限支撑，L 为在 rho(gamma)P 上消失的系数子空间。列权 w_m=sum m_ij k_j；rho(gamma)P diag(chi(g)^k)=g(rho(gamma g)P) 保证 T_g 稳定；按权重投影 q_d(P)=0，故 q(P diag(t^k))=sum t^d q_d(P)=0。适用于任意 C 系数 f，不需 f 的系数固定。MemClosureOfJumps 固定同一 P 和 k，原 tau' 经 g0 延拓、K1=g0(Kw)、cj(h)=g0⁻¹hg0 运输；K''=g0(K')K1LL'，保证系数固定，chi=chi_cyc⁻¹，权 k 的实际等变指数 −k。仅引用经典 de Rham→Hodge–Tate 分次比较；源 LocTied/period rings 与经典对象识别仍待验收。
- prop:sen-cochar-lie-548：Laurent 多项式在所有 t≠0 消失，恒等为零；代入对偶数 t=1+eps，任意整数 k 包括负数 (1+eps)^k=1+k eps，X=P diag(k)P⁻¹，方向导数为零，即 InLieZar。k 多重集=J，选取的 IsLac 权重在 C_l 保持；全局消失关系限制至真实局部分解群再运用，非反向推理。
- DivSet 接合：实际 S 为存在首一 a 次 Q、Q(rho(g))=0、(-1)^a Q(0)=psi(g) 的稠密集合；逐点选择、补集1，SenWLac 与前节 hcore 给同一 r 连续、半单、Inside/Covers、开稠密可分，GL 连续还需逆矩阵 r(g⁻¹)。PDivOne 的 VBase、ESAt、DenseUs、DetFrob 给稠密输入，保持 Frobenius 逆元与两个 (-1)^a。没有证明几何种子本身；下一轮优先 WtLacEx/StepSt 的实际疏离权重供给、GeoOne 的 JumpsOcc 与 period data、ClosedAtL/ClosedTr。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/HtCocharOf.lean | 032bb68dd88444718d1cbe34978d6fc6fcf9b25a |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PLacBridge.lean | 0ec08c6ab1aff8b3168cc2020b49753e1c0bbf18 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PGapLac.lean | 02a3317183bbd84029a7703182b77ffa3c4e892f |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PJumpCard.lean | 9ff62e4b887e742858036ba402d9f1cd78dbe34d |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivSet.lean | 31288fb6aa956a7f1b0564c455429cbd647a4bd5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/PDivOne.lean | 0be4cbe9c162097c380c15ca11c823e62890c4e5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/InsideRefl.lean | dce71220999583ccee4d97ce933e0361ed5e592f |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/RichOf.lean | c8cde3356ea572866f048e637a57f552ec5cfe18 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/MapInvMul.lean | 5f0b07b831bbe8bf0dea7ce8a5e7378a28614f0b |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/HodgeTrAt.lean | 604ffa570273fb3b322d4418da2248f8f35cdffd |
| Development/WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/StGalW.lean | 07e476260a2cab5634de8883b03bc57d3b9b7cc7 |
| Development/WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/DivWCoreLacUseType.lean | a0a538d990d60e10576c051524f821aa2c276eb6 |
| Development/WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/CocharacterLieAlgebra/StCochar.lean | bdad6d1f251b662a465a275e88d2dacfe456acae |
| Development/WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/CocharacterLieAlgebra/PCocharToLie.lean | 341aae58ea3b1dc766e9cb5fc7ed1880f3c59a08 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/MemClosureOfJumps.lean | ef7c8ab81040f769fe4b87ab71b1ffe3d8187c1e |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/VanishAtHodgeTateCocharacter.lean | 2095d6d5482b060e2859ddbda38965c732bcf636 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/VanishAtHodgeTateCocharacterStatement.lean | aa84d833c2a0853d59fd63f5d1b5e988412d49b5 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DeRhamExistsHodgeTateEigenbasis.lean | d188e48905509ac9499c92a287f71f45de4bffeb |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DeRhamExistsHodgeTateEigenbasisStatement.lean | e64c4dcf716a3386875eba21535edc421b07a497 |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TateNoTwistedInvariantsComplexPadic.lean | 48749424daa6a39a1c9ebae7f55801c8fb7946cd |
| Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TateNoTwistedInvariantsComplexPadicStatement.lean | 97093f159d574d2cdfc142b9d98b85f31232e47c |
| Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FiniteDimensionalFilDR.lean | 178fe7bdc49c43c1a4c71f2933f873131178bf78 |

共22个文件实际读取全文或关键段落。经典 Tate–Sen、de Rham 到 Hodge–Tate 比较直接引用，非标准源模型识别单独保留。I 仅逻辑归约完成，II–V 未整体闭合，终端 H 未由中文稿无条件证明。第211章证明项隔离、独立 Lean 内核重放未执行。

编译实测：xelatex、latexmk 在 /usr/bin；/mnt/data 无完整工程；git ls-remote 本仓库 DNS 失败（128）。未完成全文编译或 PDF/log 推送，不新增文件，不修改现有工作流及定时配置。

## v0.179 — WtLacEx、StepSt 与统一同余逼近（2026-11-25）

基线 44d5c3b628e718a85a02b7701c8bf5f1e6723252。原第541–548章正文 [47c512e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/47c512ead99d9af02d5be25bfa5781f0e300d675)，blob e19ca77c7ebe271873c6d26a28f12fd7f3908df9，新增7733字符，原8编号章、96个唯一标签。未新增文件及编号章。

- prop:wt-gap-robust-548：b=a+1，lambda_i=−Nb^i+delta_i，|delta_i|≤D，j_i=i−lambda_i 严格递增；j_(i+1)−j0−a(j_i−j0)≥Na+1−(a−1)i−2aD>0。N>(a+1)(2D+a)。实际 TopOf 先由 FamEx 得与 nu 无关的 d,M，再取 N=(a+1)(4d+a)+1，D=2d；FamWt 的相邻前缀和差给 2d。实际 WtBd/FamSum 供给仍待核验。
- thm:eigen-uniform-poly-548：全评估非扩张的 T_j 在有限共同本征向量和的误差上作用，单项式任意有序积、整数系数范数≤1、超度量和给所有 P 的同一误差；c_eta=−sum_{eta_i=eta}ev_x0(v_i)/ev_x0(v0)，归一化分母范数1，系数不依赖 P；不要求全空间算子交换或有限维。ToPolyX 先取 R=max(1,R0) 再取 Dense 误差 eps/R，PartFacts 分解 G，ActsBy 给本征系统。真实 Loc.frame、Dense、PartFacts 仍独立。
- lem:delta-uniform-near-548：矩阵及逆矩阵整，det 为单位；整数多项式在整点的超度量 Lipschitz 常数≤1，任意整数幂 |u^m−1|≤|u−1|（含负幂）。delta_nu=det^detShift p_nu，其中 extremal(I)=1，故误差与 nu 无关。
- prop:padic-compact-separate-548：不交紧集距离正，有限球覆盖；对坐标差的紧并 Y，以按范数升序的中心 c 乘 (1−x/c)^n，保留之前球的误差并压低当前球，近零球保持近1，Y 上范数≤1；q_a=prod_j p(z_j−a_j)，q=1−prod_a(1−q_a) 得紧集分离。无需赋值域完备或局部紧。Pieces 的近单位开子群与指定开子群相交，包含 ker phi，有限陪集矩阵像不交紧，由此取得插值多项式。多项式系数在域中，不混同 PolyApprox 整数测试。
- FamEx 实际：NeatLev/EllC/Twist/TwistBd/Kap0/Pieces/DeltaNear/FamOf；kappa=(iota j)∘cLoc(v')，M(g)=cEmb(tau,g)^−1 kappa(g)，n(g)=phi(ell g)M(g)^−1；先取 TwistBd 的 R，Pieces 误差 eps/R；对 q0 主项 P_q0、delta_nu 均近1，其余 P_q 近0，乘 F_q 后统一误差≤eps。真正 FamOf 的族构造和独立 d 未证。
- FamProj/FamWt/TopOf：有限维值域、SumRep 的独立子空间族、分量投影只在直和上与右平移交换；评估张成有限维对偶，保持圆群频率。实际 F^t_V(v)(g)=F_V(M(g),M(g))(v)(g)，算子支撑远离 w0,v' 给 M(gh)=M(g)，于是共同本征逼近及稳健 GapWt 传递。仅条件式重构 WtLacEx。
- StepSt：先取得 WtLacEx 的 mu，再固定 mu 取 smoothAt 的 N、m0 使 |l|^m0<eps；EllSt 给 m≥m0、J⊂N 及类型测试，levFacts 与 tyStep 给误差 |l|^m 的 TyEll Dense；ToPolyX、intL_congr 保持同一算子与系统，combine 截除多项式1，保留 GapWt 及权重远离不变。EllSt/tyStep/Loc.frame/PartFacts 尚待验收。
- prop:dgen-nonzero-548：三组因子 X_i^c−X_j^c、X_iX_k−X_j²（j≠i,k，允许 i=k）、prod X_i^m_i−prod X_i（sum m=a，m 非全1），不同单项式故非零，整环有限积非零；非零值给全部禁式及唯一乘积，整体非零缩放保持。不能从 DGen 非零推实际 denseGen。

### 固定上游实际读取（相对于 src）

| 路径 | blob |
|---|---|
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/LadicWeightEmbeddingOverPlace.lean | 27b0e6abc40fbf2fdefe4b7899b906a1fb4f4f01 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/TopOf.lean | 92ee0ec3e40fe0160a09d6aa28fb0041e7c6a66a |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CongruenceOddLevel/WtDefs.lean | 4898c226592de9be9b8ce62a1c687864065f662b |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SeparatingAlgebras/ToPolyX.lean | 21de9e08937c1b644f72f47d6da8d66fafd3a9a5 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CongruenceOddLevel/LacunaryBaseWeightAntitone.lean | 5fd8dddbdbc84244460d2296a8c7b512587b16db |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/FamExOf.lean | cb979d351bb451c1203d7055c1fc267e9096f221 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/FamProj.lean | 4b18b6211c962408bc9e4f9fa0f7425d29e8da23 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/FamSum.lean | a8e10e90c499063584ef6a5df9c07d694d63f08f |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CongruenceOddLevel/NotApartOfOverPair.lean | 1bd4938fc0cc75b7d0b22d587485ec57e6bc4e51 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/DeltaNearH.lean | 4733592ecfcdbb09e49472d44ebf123d89575e1b |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/FamOffHolds.lean | ce8d7d92f6dbccfc5d29a0434aaa4e9328f92755 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/LadicWeightAtEmbeddingOverPlace.lean | 2ed68a0b5faacd251b8ad8ba926eba5a0773c004 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/Pieces.lean | 4ba09cb948a4d11e621b8c294cb82f1351fcedc2 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/NearSub.lean | 69a1573f7d062ef815e32afff9381a9099551924 |
| Development/AbelianVarietyTheory/Proofs/SatakeParameters/EigenvectorSmallSubFiniteEigenApproxInequalityStatement.lean | 078d61947e034f2b72e31a582148e2b8d7fdaf94 |
| Development/AbelianVarietyTheory/Proofs/SatakeParameters/EigenvectorSmallSubFiniteEigenApproxInequality.lean | f083a0f359ffadd2cc467b3054985100a16fb57a |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/SepPoly.lean | 8032fd4ef4092960d4f39beef907eb27160cbccc |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/KaplOf.lean | c247870e47c05ceb7c852d80a266ff826fc38f7d |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/KaplFin.lean | d692ed5e6f2cb5ce33f1cbe6e65e7d6477970e3c |
| Development/AbelianVarietyTheory/Definitions/GaloisGeometry/LimWPhi.lean | c0dfe821f546e7a2016a32872f1511fa64f800b1 |

20个文件实际读取全文或关键段落；WtBd.lean 路径404，不计入。后续优先定位 wtBd_of、FamOf、EllSt/tyStep、ClosedAtL/ClosedTr，不重复插值代数。I仅逻辑归约完成，II–V未整体闭合，终端H未由中文稿无条件证明；未独立 Lean 重放及第211章隔离。

编译实测：xelatex、latexmk 在 /usr/bin，/mnt/data 无完整工程，git ls-remote 本仓库 DNS 失败（128）。已读现有 .github/workflows/grh-closure-tex.yml：push/dispatch，main/closure-main 双入口，contents: read，上传 Actions PDF/log 产物而不提交至主分支。本轮不改工作流或定时配置；未完成全文编译或 PDF/log 推送。

## v0.180 — FamOf、WtBd、FamSum 与 EllSt/tyStep（2026-11-25）

基线 1a8fce637f312052ab85e36358d59e02e1199d1a。原第541–548章正文 [71d41bf](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/71d41bf99b75789c25c9cdc46da81738d0ce3c9f)，blob aac46d0f0b7081cc888df14cafd5b5d16d140356，新增8389字符，原8编号章、102个唯一标签，未新增文件/编号章。

- prop:wtbd-fourier-548：经典最高权重支配给圆群 t_k(z) 的所有频率≤p_k(kappa)，U(a) 不可约性使非零稳定集合张成全空间，最高权向量系数非零，故统一上界 s≥p_k(kappa)；非零向量所有系数频率≥s 则 s≤p_k(kappa)，否则两频率空间相交为零。SqExpH 的真实单项式频率 D*detShift+sum rowDeg、DomOf 的行次数支配与非负性给下界 −a|detShift|；WExp 的 d0=sum|W_i|+a|detShift|，共轭嵌入 z→z^-1 保持对称界，纯张量生成保留。经典最高权重理论的引用限于识别后的实际 sqRep。
- thm:famof-uniform-548：真实 B_nu(y1,y2)(v)(g)=sum_q P_q(n(g)y2) delta_nu(X_q n(g)y1) f_q(v)(g)。多项式右平移的次数空间与有限维表示矩阵系数空间经 n 拉回，IsNrm 的 left/lev/inf 及实际有限/无穷分解给连续、有限位光滑、无穷位有限型；点乘及有限和保持。有限值域可依赖 nu,X，而 d=max deg P_q+d0 独立。fix/inf/up 直接代入，up 是右乘上三角；le 的频率上界为 p_k(nu)+d，ge 必须固定 y1=1，delta 因子常数，得到下界 −d。逐项匹配 Fam 七字段，非一般非紧群自守增长条件。
- prop:famsum-prefix-548：同一非零 U 分量，EmbProj 等变 p 的非零值集合在 U(a) 稳定，Fam.fin 的点评估张成对偶，le 得上界；QR 分解 y1=ub、up 非零因子及 inf 得某个 B(1,y,v')≠0，另选在此值非零的 p；t_k(z) 作用给 z^p_k(nu)*pB(1,t_k(z)y,W.rep(x(z))v')，ge 得下界 p_k(nu)−d。相邻前缀差给 2d。EmbProj 可由实际直因子/中心化及全局不可约性推出局部同型简单模和，经典半单模直和给指定非零值的分量投影，不需全局有限维。源群同构/权重模型仍需识别。
- TwistBd：C∩C0 在紧 C 内开，有限左陪集 c(C∩C0) 上扭曲形式相同，对有限代表用原评估界，R=1+sum|R_q|。SumRep 在实际代数半单分解下有限基向量各取有限简单模、删除冗余即有限直和；正定不变内积本身不自动保证任意无限维表示代数半单性，保留实际离散谱、光滑有限型供给。
- thm:ell-local-type-548：F/Q_l 有限，取充分大 m≥max(m0,2)，J=1+l^m M_a(O)，局部矩阵 log/exp 给无挠；O 自由 Z_l 模且 1 原始，取 phi(1)=1 mod l^m、phi(l^m O)=0。剩余域不可约 a 次伴随矩阵 Bbar 提升 B，theta(1+l^m X)=phi(tr BX)，交叉项消失、核含 1+l^(2m) M 给连续。任意非零真子空间 W 的饱和格为直和因子，Bbar 不保持其非零真剩余空间，取 w,f 整且 f|W=0、fBw 单位；X=(fBw)^−1 wf，X²=0,tr BX=1，theta(h)=1 给满射。对任意真抛物旗选 W0，对 W=g^-1 W0 取得 h，则 ghg^-1 在幺幂根基中，Jacquet 商 [rho(g)v]=chi(1)[rho(g)v]，非平凡 chi(1)≠1，原不可约性给商零。a=1 用 B=X=1，抛物条件空真。无需角色本原、无需 l 为均匀化元；实际局部模型/旗定义运输待验。经典局部 log/exp、DVR 饱和格、有限域扩张、有限群角色正交直接引用。
- prop:ty-step-char-548：C=lev(K,w0,J)，D=C G_inf，lambda 经有限投影延拓；在每个双陪集选代表，ell(gamma g d)=lambda(d)，紧共轭离散有理点交为有限群，J 无挠消去差，故良定义，开核给局部常值。F_chi=chi(ell) f 保持 K 固定、C 角色等变，真实自守分解供给 HasTypeVec，前述局部类型给 cuspidal。G=−sum_{chi≠1} F_chi，f−G=e f，e=sum 全角色为 l^m 或0，|e|_l≤|l|^m；不除以 l^m。接上上节 ToPolyX/StepSt，仍保留 LevFacts、Loc.frame、PartFacts、实际自守分解。

### 固定上游实际读取（相对于 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations，除注明外）

| 路径 | blob |
|---|---|
| WeightCharacters/ExistsDual.lean | a07db1d9dcbb0310812c9144f54f49add0468c32 |
| WeightCharacters/FamOfOf.lean | 0ffd3775ca054f4468f8eeea408346edfc691b50 |
| WeightCharacters/FamOfA.lean | e2823c9a7e8ef1947130193bc6139a34245af88c |
| WeightCharacters/WExpH.lean | 6af9d65d9aa1d2dd1bba51bb4d9c03552664d5fc |
| WeightCharacters/SqExpH.lean | 4706862b486bb96c5365664da6fa1e635600a74f |
| WeightCharacters/DomOf.lean | e75ddc0fbe2d0523d84be35ccb45731962198d68 |
| WeightCharacters/NrmAut.lean | dfbff7e9c449fe31cd2f63ea81a69d776bda0417 |
| WeightCharacters/AutCrit.lean | 24b4cb9bf4cf05ade1bdcef9f4db0b9933fe79e5 |
| WeightCharacters/AutMul.lean | 9c6bd36d505ae76f4ae4cda96d10dc17c5c7f2fa |
| WeightCharacters/RFinEx.lean | ca3e7859012363ee0d7ae8e64482b6c265b82864 |
| WeightCharacters/TopUpOf.lean | 37ea723bbd51fec5bd5f166de1cfdfc7e2bb059e |
| SeparatingAlgebras/TyStep.lean | e825d273a60faca9a91ff2b2a961438305d47286 |
| SeparatingAlgebras/CharSum.lean | 0ad89fc1815c07185c4895ae46e863e6c9b274de |
| SeparatingAlgebras/TwistPart.lean | a6e281b10539b1cb99996f8e10cba21742ecf1b2 |
| IntegralStructures/CongruenceOddLevel/ExistsEllType.lean | c8113fcdec8f5abec08f3176fec0ea145e4112c7 |
| WeightCharacters/SumRep.lean | 2c935c93f28f01ce52274e9e6da978785bfdf87c |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsTorsionFreeSurjZmod.lean | 2731938b656081b55d2bce2fbcf913777f64c9cd |
| WeightCharacters/PevExp.lean | d7fb2195e591de39bbeebe9b09f1f6c216ac706e |
| WeightCharacters/FamOfApply.lean | e7c0972315cc18a38dc08221b41509a0b8c77c4a |
| WeightCharacters/DeltaNear.lean | 4a125469bed0bd8841be05f358750e661db68d38 |
| WeightCharacters/TwistBd.lean | f5b34505a580645e09c0293d0e141038070aca46 |
| WeightCharacters/EmbProjHolds.lean | 4e2a02762701fe0f6cd09751dd8cd2a42bf368f3 |
| SeparatingAlgebras/EllPf.lean | 5188829c4efa63cb10ec2ceae71fce0020840683 |
| SeparatingAlgebras/KerOpen.lean | c404d439d31f584a9bbf0758a1e0034865346343 |

24个文件全文或关键段落实际读取。下一轮优先 NeatLev/EllC、实际离散分解与 Loc.frame/PartFacts/DenseGen，或 ClosedAtL/ClosedTr 的局部闭性；不重复本轮局部类型和权重族代数。I仅逻辑归约完成，II–V未整体闭合，H未由中文稿无条件证明；独立 Lean 内核重放及第211章隔离未执行。

编译实测：本轮 command -v xelatex/latexmk 均为 /usr/bin 下，/mnt/data 无完整工程，timeout 8 git ls-remote 本仓库 HEAD 返回 Could not resolve host: github.com（128）。未生成或推送新 PDF/log。既有工作流和定时配置未修改。

## v0.181 — NeatLev/EllC、FrameW、有限 l 群代数与 DenseGen（2026-11-25）

基线 1bc85764e797778cd78319a1a332d3ec6dd93f79。原第541–548章正文 [1a56915](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1a56915efd239506a58fa91c9ade5ec7ea25d611)，blob 39a262f72d034efb40db154900fc4b9c7e66b6f0，新增7158字符，原8编号章、107个唯一标签。不新增文件及编号章。

- prop:neat-level-frame-548：紧 CG_inf 与闭离散有理共轭群交有限，无挠局部投影迫使 c_u=1，数域嵌入单射迫使 gamma=1，有限投影给 c=1；双陪集选择 ell(gamma s c x)=c 良定义，给三条 IsEll。实际 NeatLev 取 smoothAt 的 N 内 Tower J0，C=lev(K,w0,J0) 包含 K，远离 w0 的 v' 投影不变；包含标准紧群的紧投影由 Cartan 分解及对角元整数幂有界性等于标准紧群。原 K∩cLoc(v')^-1(Kv) 固定性运输到 C 对应交集。仍须实际 Tower/LevFacts/群模型识别。
- thm:frame-uniform-548：b(g,v)=rho(M(g))v, M=cAll^-1 kappa，v 在多项式系数单位球。系数泛函有限张成对偶及 l 幂缩放，给线性泛函界与分离性；多项式代换、det 正负幂与源 SizeLe 指数 D=a wtSize 保证 rho(A) 系数增长≤R^D。真实有限类集 g=gamma s x c 的评估变为 f(rho(M(s))rho(kappa(c))v)(s)，紧 C 在有限 l 上素位统一分母 d，有限代表线性泛函给全局有界。对任意线性 F，t_j(h)F(b(g,v))(gh)=F(b(gh,v'))(gh)，v'=t_j(h)rho(kappa(h)^-1)v 仍在单位球，由 l^-dD 与 l^dD 抵消；超度量和给非扩张。Kappa 必须选与 iota^-1 tau 相容的完成域嵌入，标准局部赋值延拓给范数界。真实系数模型、SizeLe、有限类集、水平存在仍须识别。
- thm:groupdet-half-548：有限 l 群 H 的 F_l 模由轨道计数获非零固定向量，逐商获完整旗，整数提升换基 Q0,P0 不必互逆。A_hg=a(hg^-1)=sum a(u)R(u)，A'=Q0AP0 秩≤r，存在整系数范数≤1 的 B 使 A'+lB 上三角且对角为 s=sum a；按列行列式展开给 |s|^|H|≤|l|^(|H|−r)。右平移稳定 P 的任意范数≤1 湮灭泛函 a 使 P⊂ker A^T，故 |sum a|≤sqrt|l| 当 2dim P≥|H|。取基列最大非零行子式归一化，Cramer 给其余行系数范数≤1，构造坐标湮灭泛函并令 c 在主元坐标等于常数1，推出 max|1−c|²≤|l|。无须赋值域完备，覆盖 HB/DetLow/FixVec/Flag/TriMat/GroupDet/Alg 及 AlgC 标量运输。
- prop:step-dense-548：实际 C' 正规、H=C/C' 有限 l 群，Psi(phi)=phi(ell(g))f(v,g)，好坏 A+B 覆盖固定空间。P=Psi^-1(A) 的余维≤dim B（映入 (A+B)/A），不要求 A∩B=0。满射和等变使 P 右平移稳定，2dim B≤|H| 时调用前证得 G=Psi(phi)，f−G=e f，|e|≤l^-1/2。逐次对余项应用，有限 m 得 |e_m|≤l^-m/2；所有 G_m 留在同一好部分，不取无限和。StepPf 的实际 J0/Jn 由 Tower 的正规、指数 l^n 与紧开给有限 l 群，LevFacts 的截面给满射和核；PartFacts 五字段中好坏覆盖依赖实际自守代数分解，其余直接由固定性/正规化/有限和定义传递。
- CountGen：对有限 S 各坏谱 B_w(n) 最终维数≤eps|J0/Jn|，eps=1/(2(|S|+1))，共同 n=max n_w；坏谱和维数界给 2dim B≤|H|。CountCore 的评估单射、固定子空间的正交基给 dim≤HS²；真实支撑分离使每行无交叉，HS²≤|X|d²M0² sum|t(h)|²。此处为复范数，非 l 进范数。NeglAt/GlobOp/Small 的实际小 L² 算子、局部球形 Plancherel、类集数及支撑分离仍待验，不将有限群逼近冒称为完整 DenseGen。
- 下一步直接核查 Small/LocOp/Planch/Count 的真实局部球形及坏谱计数，另保留 ClosedAtL/ClosedTr。I仅逻辑归约完成，II–V尚未整体闭合，H未由中文稿无条件证明；未执行独立 Lean 内核重放及第211章隔离。

### 固定上游实际读取（相对于 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations）

| 路径 | blob |
|---|---|
| WeightCharacters/NeatLev.lean | 3553433af7aa290b9d0cdfdefb031402d3f1d8f9 |
| WeightCharacters/EllCOf.lean | 9c2cb58e0a5cc7bf6284d6c65590b376121e3393 |
| SeparatingAlgebras/FrameW.lean | 5c313ef72e7b31655ad7b65912f360fb794181c6 |
| SeparatingAlgebras/DenseGen.lean | e5be68d5acc2307f4085a95d32e42c100d011c41 |
| SeparatingAlgebras/StepPf.lean | c51be5053837cb0d1ddb38c09b0a4a89d9206a6c |
| SeparatingAlgebras/StepCore.lean | c73c71093f4cfd6e7d60b09511817d4038440db9 |
| SeparatingAlgebras/CountGen.lean | e7cc9356e1e198190b3c4f474121b858f467e9bd |
| SeparatingAlgebras/PartFacts.lean | 643a2b13d307830c67415bc0dca2f126c80132e5 |
| BlockCharacterApproximation/NeatOfPlace.lean | 56bb45cfd1f4f3401d838c06c3a0613dd2b3adb7 |
| SeparatingAlgebras/GroupDetAlt.lean | b79842ba534a423cbcc38d8d51d8540299105dc8 |
| SeparatingAlgebras/RhoBound.lean | 8dce0335d3d5a821fd442d22638a71f256e4c3a2 |
| SeparatingAlgebras/LatFacts.lean | 7dec9d391ff0c0a927e6842e5b7514d1e6a0ccc1 |
| SeparatingAlgebras/DenomBdd.lean | 679fc0618a88f8361b350a72b2f78ae1d914d71c |
| SeparatingAlgebras/AlgPf.lean | 0e1ce9c40d377ae003230f464909763c92cbf719 |
| SeparatingAlgebras/GroupDet.lean | 5129c3f062201e4c6c76d183a27c19aa0ff3555a |
| SeparatingAlgebras/NeglAt.lean | a952ccc43ecb4d13572f9403d45b64e836af15fd |
| SeparatingAlgebras/NormMapIntegerLeOne.lean | 72e2da6a2fcea0e3f6a10aebe1802d859634d5c9 |
| SeparatingAlgebras/CountCore.lean | 29e2e36eb7c0f185a464f8a370ca9cd271efc581 |
| SeparatingAlgebras/BlockBoundTheorem.lean | 915bc78a1103ee1428e9f685693439f92251d39b |

19 个文件全文或关键段实际读取；Step.lean、AlgC.lean、Kappa.lean、Count.lean、Small.lean 路径404，不计入。经典 Cartan 分解、轨道计数、Cramer 公式、秩-零度等直接引用。

编译实测：/usr/bin/xelatex、/usr/bin/latexmk 存在，/mnt/data 无工程，git ls-remote DNS 失败（128）。另核实此前 workflow 查询接口只返回 PR 触发的运行首屏，故空结果不能断言 push 触发的工作流未运行；此前台账所有空运行列表应按此限制理解。本轮未取得可验证的当前 PDF/log，未推送编译产物，既有工作流及定时配置不变。

## v0.182 — Small/Planch/LocOp 与坏谱维数统一计数（2026-11-25）

基线 87061195885e798c5d39fe8b695c7694766d5aac。原第541–548章正文 [e421a0d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e421a0d986f6096ee38fed4e6c2f322812f9ac87)，blob 8df9f4039854dbec2ace7ccdc7cf502acd1005f3，新增5661字符、原8编号章、112个唯一标签。未新增文件或编号章。

- thm:small-symmetric-test-548：P=prod_sigma Phi∘sigma 非零且对称，P* 反指数共轭系数，环面上 PP*=|P|²。非零多项式环面零集零测度，由变量归纳、非零系数截面、Fubini；c=(1+max|P|²)^−1，p_m=(1−cPP*)^m 在全部复非零参数的 Phi 零集为1，环面上由支配收敛得平方积分→0。保留非 tempered 参数，不从球形性推 Ramanujan。
- prop:planch-locop-548：直接引用经典规范化 Satake 同构及 Macdonald 球形 Plancherel，单位环面密度为正归一常数乘 prod_{i<j}|(1−z_i/z_j)/(1−q^-1 z_i/z_j)|²，有统一有限上界。标准 Haar mu0(K0)=1 下取 f0 的 Satake 变换 p；任意 mu=m mu0 下 f=f0/m，保持变换/卷积，有限右陪集代表 h(g)=m f(g)，sum|h|²=m int|f|² dmu=int|f0|² dmu0≤C_F int|p|²。在球形固定向量上作用 p(z)，不要求 z 在单位环面。经典引用 Macdonald, Spherical Functions on a Group of p-adic Type (1971)；Aubert–Plymen, C. R. Math. 2004 DOI 10.1016/j.crma.2004.03.026（公开文献检索核对公式及书目，不声称逐页阅读）。实际 SphDict/qF/integralGL/satakeTransform 及生成元 q^{r(a−r)/2}e_r、中心元逆的归一识别仍需逐定义核验；若取逆参数，必须同步运输坏谱测试。
- prop:count-cover-sep-548：C_n=lev(K,w0,J_n)，实际 LevFacts、LocComm 与经典有限类集给固定 S 及各层代表 s r(q)，数量≤|S||J0/Jn|。固定有限支撑 T 的碰撞 sr t'=gamma(sr t)xc，gamma=s t'(r c^-1 r^-1)t^-1 x^-1 s^-1 落在固定紧集，交闭离散有理点有限。非单位 gamma 的 cLoc(w0)(s^-1 gamma s) 非单位，由下降 J_n 最终排除；碰撞却由正规性迫使该值在 J_n，故 gamma=1。有限/无穷交平凡给 x=1、c=t^-1t'；w0 投影1及 LevFacts 核判定给 c∈K，支撑代表分离给 t=t'。先固定支撑再选共同深度，不能交换量词。实际局部因子、类集有限及群模型识别保留。
- thm:bad-spectrum-count-548：Small 给 p=1 于坏谱，LocOp 的支撑经分裂位嵌入且系数保持；GlobOp 的实际局部组件标量运输及 PartFacts 有限和给全坏部分算子恒等。先取权重界 D=d²M0² 与 S，再令 sum|h|²≤eps/(D|S|+1)，固定支撑后取 Sep 的深度。CountCore 的评估单射、Hilbert–Schmidt 界给 dim B_n≤D|S||J0/Jn| sum|h|²≤eps|J0/Jn|。真实局部张量组件供给不能仅由群同构代替。再接 CountGen 共同层、v0.181 的有限群迭代得 DenseGen 条件式完整数学链，并接 ToPolyX、StepSt、CongUWG，不重复既有代数。
- 验收：Small/Planch/LocOp/Count 的数学核心已重构，实际 SphDict、GlobOp、Tower/LevFacts、有限类集模型及全局自守代数分解仍须识别；未宣称 DenseGen 无条件闭合。下一步优先 ClosedAtL/ClosedTr 与 GeoOne 真正几何供给，避免继续扩写经典球形理论。I仅逻辑归约完成，II–V未整体闭合，终端H未由中文稿无条件证明，未执行独立Lean内核重放与第211章证明项隔离。

### 固定上游实际读取（相对于 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SeparatingAlgebras）

| 路径 | blob |
|---|---|
| SmallPf.lean | 28f1e2f1d0a3737b7ec3ff9d19749a7e941e8611 |
| EigOfHasSat.lean | 095bc41c2f8f330a09f3ee428bcfd0ea94c0eea5 |
| GlobOp.lean | 3437c59e7f7b086cfde89a1eaa87870ad1f4ebca |
| OpOfFinsetSum.lean | 05f77fbe0a8d36fa52425b3515bc2450617212f4 |
| Planch.lean | e71c371626ba824b6e6a0ea1f3e60f133b365640 |
| RatFin.lean | b92dd78e2aa8f4e37f3f0f28a3986f1bb221b3c2 |
| StLocB.lean | 3bbf932cf3a7b1937a49c9cd5259b366711b8e30 |
| RepsEx.lean | 4d29e397b6ec369e9391e62527c33eae3d9a7f02 |
| EqOneOfFinInf.lean | a5fa4058f50febc9e58b2458d8d1a857c2c6a47c |
| CoverPf.lean | 9f0fd28ffde8865c963546d14374ecc31d362a8a |
| StarEx.lean | 655fbcc21bd60f101f24e7b65c7271c274c642bf |

11个文件全文或关键段实际读取，Cover.lean、Sep.lean、SymEx.lean 路径404，不计入。SymEx 的一般对称化已直接给出证明，不声称读取其具体实现。

编译实测：command -v xelatex/latexmk 均在 /usr/bin，/mnt/data 无完整工程，timeout 8 git ls-remote 本仓库 HEAD 返回 Could not resolve host: github.com（128）。工作流查询只覆盖PR运行，不能排除push构建；未取得可验证的新PDF/log，未推送编译产物，未改变工作流或定时配置。


## v0.183 — ClosedAtL 矩阵层、Reads 与两类迹极限（2026-11-25）

基于 v0.182。原第541–548章正文 [dbcab1a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/dbcab1adfad13b4473e911d6e5b15d2d4846c368)，blob f6eadba68082e6da1244052c8156281924916dd0，新增6544字符、原8编号章、117个唯一标签，新增环境配对、内部引用静态检查通过；不新增文件或编号章。

- prop:layer-sst-548：实际 Layer 的 indep/span/reads 使 qRep 等变同构于各有限域表示限制系数后的 a 个列副本的直和；标准半稳定、晶体周期比较及限制系数维数公式直接引用，保留实际周期环识别。不从 Reads 单独推满射。
- prop:reads-quotient-548：L 线性投影 p 与矩阵读取 Phi 给每个 v 的等变 F_v，F_v(e)=v；对有限基取直和满射。标准 de Rham/晶体范畴子商封闭传递，不将某个 F_v 假称满射或 p 假称连续。
- thm:cover-trace-limit-548：令 t,v 为实际底层读出，T_m=sum f(c_mk)t_mk，C_m=sum f(c_mk)。同一精度 N 下取 m≥N，三误差由 unit/trace/hcomp 给界；超度量最大范数及矩阵幂伸缩得到 |X_j−C_m S_j|≤tau B^j ell^(-N)。真实 reads.one 给 X_0=a，S_0=a 由 lay_pos 及实际层的零次迹给出。故 |1−C_m|≤tau ell^(-N)/|a|；不假设 ell 与 a 互素，固定 j 令 N→∞ 得 X_j=S_j，无维数因子，无矩阵族逐项收敛假设。代入同一嵌入的 Hodge 幂和及前文 Newton 恒等式。
- CoverExists 取同一底层整数格、c,K，有限迹组合精度 ell^(-(n+K+c))；递增 U_n、补零系数与累加 M_n 保持层参数，CoverPull 预合成不改矩阵读出、单位、迹等字段；仍待实际小迹整除、格层及过渡矩阵验收。ClosedOfCover 的 BK 有界 frame、极限 frame、周期算子及近似交织供给未由迹极限推出。
- prop:closedtr-separated-548：固定 c1,c2 后对所有 M 得 ell^M | ell^c2 s，由 A_cris 的 ell 进分离及无挠性得 s=0，违背 s 在 B_cris 中为单位。实际 TrStep 用 Func、TrId 及整提升将非零差的 q=λ(ell^c1(p−θ))、|q|≥ell^(-c2) 运输至整除条件；不得把 c2 随 M 改变或将 B_cris 当成数值范数空间。ClosedTr 首调 ClosedAtL，FixOf 处理正负次数，Tie2 读取同一算子；保留 OpEx2、Func/TrId、周期环与实际几何供给。
- 验收：I 仅逻辑归约完成；II–V 尚未整体闭合，III/IV 共用 Row0b 的局部闭性已经缩减为上述底层实质义务，H 未由中文稿无条件证明。下一步只攻 BK 有界极限格与 OpEx2/Func 的实际供给，并检查其是否依赖待证局部闭性。未独立 Lean 重放、未取得第211章证明项隔离。

### 固定上游实际读取

| 路径（相对于 src/Development） | blob |
|---|---|
| AbelianVarietyTheory/Proofs/SatakeParameters/ClosedAtL.lean | e753f7049a19140753f09ed6a428852c55c8ae63 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ClosedOfCover.lean | 75f051622de0fdbd68c7fd282ebc5073aa53c3d4 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CoverExists.lean | f96471e338f7278e7910dea1f7f2f727e3ea9049 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CoverPull.lean | a35eddb07fa131c745daaf3a3dc94144d01912c3 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/TracePowEqAlongLatticeTowerCoverStatement.lean | 20a3c4525b3493e056fd2d124d4bf8b45b85a0 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/DeRhamCrystallineOfLatticeReadsStatement.lean | 3da3352f410a0da6baeeb1ad3df1788d834968f4 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsSemistableLatticeInMatrixAlgebraLayerStatement.lean | e19505eadd3e31c4eb8c1eb3c4357a236cfe7386 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/TracePowEqAlongLatticeTowerCover.lean | 6cab4bb66c43a519e35351c6596de7f76f25e62b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/DeRhamCrystallineOfLatticeReads.lean | bffe3404cbf57594315e5d8f2cd528c687ceb3ba |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsSemistableLatticeInMatrixAlgebraLayer.lean | 1cb974b2e6cfd4503753e44dbfd4c8b95d23bee1 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiOfClosedTr.lean | 2108ef705af4162e5c4b7bd1e246e51892cdb27d |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiHolds.lean | ceb6d1b66e94ecd6d8e2522b1c7daa55d079fa34 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/TrStep.lean | 079aad85d3c8f42ff1b49f07fbe90f9c7a8de08f |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/TrLimHolds.lean | 028eaf4e61aaace2324eb283101a3871bcfe40f5 |

14 个文件全文或关键段落实际读取，TrLim.lean 路径404，不计入；实际为 TrLimHolds.lean。编译实测 xelatex/latexmk 存在，/mnt/data 无完整工程，git ls-remote DNS 失败（128）。现有工作流未改变；本轮未取得可验证的新PDF/log，未推送编译产物，定时配置不改。


## v0.184 — BK 相容极限、饱和格、晶体传递与周期算子（2026-11-25）

基于 v0.183，原第541–548章正文 [e4f7a9f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e4f7a9f3a92b5a5e5b4b3eea4233f2678773071f)，blob 944e45fb6806ce5d45f7d627e7da0d35e8dfb864，新增9660字符，保留8编号章、126个唯一标签；新增环境及引用静态检查通过。不新增文件或编号章。

- prop:bk-etale-adjust-548：T_{k+1}≡T_k U_k mod ell^{k+1}，由实际 OE 逆封闭，C_{k+1}=U_k^-1 C_k、D_{k+1}=D_k U_k，调整基 T_k C_k 构成 Cauchy 列且极限模 ell 可逆；R、R' 分别乘 D_k 与 C_k 保持两模幂式。单层基、过渡全忠实性、OE 逆封闭尚待识别。
- prop:bk-image-ml-548：固定精度 n 的下降像包含共同 X^{c(n)} 倍子像，商为有限 S/(ell^n,X^c) 模的商，故稳定；取共同深层给稳定像之间满射，完备性得指定元素的相容提升。不能假称 W(C^flat)/ell^n 有限。模1（即 ell^0）为空要求；精度1用公共 X 分母得 V mod ell 为 evW(X)^h I，真实 OE 逆与 Ainf 极点识别另需供给。
- prop:bk-saturated-free-548：实际模 ell 经可逆矩阵 P 送入 k[[X]]^d，DVR 子模自由；提升基、ell 饱和迭代及完备系数环给全格生成，满秩列迫使秩 d，模 ell 行列式非零给 W 可逆。SatLat 的 P 来自统一 flat 分母及 evRed 饱和，后续 TwistedMatrixCongruenceLiftSequence、统一有界逆、DescendRightInverse 保留。
- lem:ainf-sat-witt-548、prop:bk-frame-cr-limit-548：完美 Witt 展开证明 ell 饱和及主理想闭性（生成元在 W 为单位）；Link 的固定 r 使 ell^r eps_0≡R eps_m g(G) mod ell^n，逐项得到 eps_0 属 Ainf；层晶体及 g(G)−G mod ev(X) 得晶体分支。IsDR 使用有限 Eisenstein 商与共同解而非晶体条件；实际统一 c,k0、gamma、周期理想闭性保留。高度升降保留 T,eps，降阶须 E 同时整除 A,A'；真实 seed 与 Hodge 极点界未验收。
- prop:func-intbasis-548：经典估值环有限生成无挠模自由，有限输入的整坐标，选 z 最大坐标并延拓泛函得 |z|≤|lambda(z)|≤1、|lambda(x_i)|≤1；不声称全局有界，无须离散赋值或完备。
- prop:trid-matrix-548：D=VP−PV'、b=Pe'−e，De'−Vb=Ve−PV'e'，层读出以 lambda∘(c_k·) 代入，三项抵消得到 sH(p−theta)，不将 H 当域同态。
- prop:op-link-548：两项模理想交织用 WZ*(PZ'−ZR)Z'*−b(PW'−WR)Z'* 接合，无须除以整环中的 b。OpOne 的公共 s=phi_2(a)^{3N} ell^{4k} phi_1(a)^N，由 Z=a^NU 及反序乘积推出；固定 SecU k，先 LinkZ 所需 n，再 hlink(max(n,M))，FixW 保持两种 Frobenius 同余。实际 SecU/InvQ/InvU/LinkZ/FixW 及周期意义仍待验收。
- 验收：III/IV 共用局部闭性进一步拆为实际格、周期环和几何供给。I 仅逻辑归约，II–V 未整体闭合，H 未无条件证明。下一步直查 LatticeApproximationMittagLeffler、单层 seed、统一右逆与 SecU/LinkZ 真实底层；不重复本轮代数。独立 Lean 内核重放及第211章隔离仍未执行。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsDeRhamFrameLimitLatticeBreuilKisinTower.lean | 06af51fbafc13bb4efecb542bfa2ccb7fa9e782b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrameSemistableBoundedJumps.lean | 2c3fae97c61580219efbce22d3a2b3e56288732c |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinBasisLimitLattice.lean | 7692409a29558c5e81697aae47d98c3af7da83c3 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinLatticeFrameOfLinkedPreframe.lean | 8fb001feaa89f115b2726ecf3d7f482fc681748b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsDROfLinks.lean | da5751f90de017d2a66e048390a3ae04980c6409 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinFrameIsCrOfLinkedTower.lean | 044fef01c547594b806bade652d28bdd9063db27 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrameHeightOfJumpsLe.lean | ffe59221b714a6a2f51756143f9685881d250070 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfPrincipalIdealSaturatedClosed.lean | db4ca656be09b94e4048cb98b6c503c6a2adf7e8 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinQuotientEisensteinCompactness.lean | ce379b6bdafc9e334ad03c806c16f2b2f14be0ba |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SaturatedAinfLatticeFreeOverBreuilKisin.lean | 820cebcb949727163dd7945f9092dc2c2f2ba962 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfClosedMembershipLimit.lean | e8cf649e6e1a06b701ae0e635adb788005dd1438 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/LimitVectorsInvertibleBasisOverOE.lean | 9271f89c3671b8c5a50250fe4ba3898a200e6750 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/MittagLefflerImageBreuilKisinModPow.lean | e74d826311d3212d3d7b7ef6f6b26b37e976d827 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsEtaleBasisLimitLatticeTower.lean | efc756254ebcee787ce1a8a015c6893b45b3502d |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/IntBasis.lean | fdd42d4b623cc82c6f8b01119f2133df9a357fc7 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/FuncHolds.lean | 5240397f1fb7f8dd1613e4be4f4ca8da7ecf9ed7 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/TrIdHolds.lean | 7ce72c50410175c6d72fe11a73cf12ccbf5a54f6 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/OpExHolds.lean | 0ecf1703b6c60a5c1851d3ca5c8dc3c77a4af4af |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/LinkOp.lean | 2ca5924b3ef66254c53b5ad7a45227bae9ad393d |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/OpOneHolds.lean | 72077a1dcf4df289d3565d0668cd713ba59be5af |

20 个文件全文或关键段读取。本轮编译环境实测 xelatex/latexmk 在 /usr/bin，/mnt/data 无完整工程，git ls-remote DNS 失败（128）；未取得可验证的新 PDF/log，未推送编译产物，既有工作流及定时配置不改。


## v0.185 — 统一分母、下降右逆、CoreU 与 Frobenius 收缩（2026-11-25）

基于 v0.184。原第541–548章正文 [b1fb81e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b1fb81ed233da5d94542992eedd9b74019138674)，blob 94c8252a68b0165902394155879f881bc42451be，新增9461字符，保留8编号章、135个唯一标签；新增环境及引用静态检查通过。未新增文件或编号章。

- prop:bk-flat-den-548：秩一完美估值环选 h 使 flat^h/a0 整，Teichmuller 提升得 ab=x^h+ell v；几何和恒等式得 x^{hn}−at∈ell^n A。a=tau^{2N}，c(n) 与层、维数和向量无关。flat 非单位来自 theta(ev(E))=0 与 Eisenstein 模 ell 关系。
- prop:bk-coeff-descent-548：有限个 OE 系数取公共 X 分母，模幂注入降至 A，再用 S 线性收缩 c0（TopBasis 对应1的坐标），映回 W 约去单位 X 幂，保持精度。收缩存在仍依赖 TopBasis 实际构造。
- prop:bk-ml-den-supply-548：a=yY'_m S_m Pi_n Y_n e(s)，T_mY'_m=tau^N I，Pi_m S_m≡I mod ell^m，故 T0 R_m a≡T0 R_n e(X^c s) mod ell^n；约去 T0 后系数下降。统一子像依赖已明确落到单层 bounded poles、TopBasis 与塔字段，不假设整数塔精确分裂。
- prop:bk-uniform-right-548：Y'=tau^M Y^{-1} 的整性由 Witt 闭性及任意精度近似得出；近似 Ye(R)Q≡tau^M I 左乘 Y^{-1}、右乘 Y，再以固定有限坐标组合 L=sum t_j c_j 得 G=L(QY)，RG≡ell^r I。坐标理想 I 的 ell 饱和 P 由 DVR 与 Nakayama 为主理想(g)，Frobenius 相容及 Krull 交给 phi(g)|E^M g；源用 Weierstrass、Eisenstein 不可约及 not_expand 得 g 单位。实际 expandCoeff、not_expand 和 TopBasis 的严格构造仍未验收。
- prop:acris-growth-548：标准除幂 xi^ell=ell! gamma_ell(xi)，xi≡u^e mod ell，给 ell|u^{e ell}；指数压过线性得 ell^{cn+M}|u^{ell^n−1}。实际 Fontaine 周期环及除幂接口识别保留。
- prop:acris-zero-ap-548：对 D∈uM(B) 且 ell^cD−F phi(D) F'∈ell^{ct0+M}M(B)，归纳 ell^{ct}D=u^{ell^t}N_t+ell^{ct0+M}H_t；取 t=t0 后无挠消去 ell^{ct0} 得模 ell^M。精确版由分离性得 D=0；统一精度无维数或矩阵系数界，合并 ZeroAp 与 AcrisFrobeniusMatrixEqZeroOfDvd。
- thm:acris-coreu-548：h=2N，P_{j+1}=alpha phi(P_j) beta'，对称构造 P'，P_jP'_j=ell^{2hj}I。差分 ell Delta_j∈u^{ell^{j+1}} M(B)，经增长界与无挠性得 Delta_j=ell^{(h+1)(j+1)}u C_j（j≥j0）。显式收敛级数 S_m 保留 u 因子，不假定(u)闭；Q=ell^{j0}S，k=(2N+1)j0，QQ'=ell^{2k}I，Q,Q'≡ell^k I mod u，Q beta=alpha phi(Q)。SecU 由 f_A(E)=ell v、f_0(E)=ell w 的单位归一恢复；周期环单位性与实际比较仍待识别。
- prop:acris-link-rec-548：D=R1Q1−QR0，s=(ell v)^N,t=(ell w)^N,h=(v^N w^{2N})^-1；ell^{3N}D−ht a phi(D)b1'=ht Da phi(Q1)b1'−hs Q Db b1'。两缺陷模 ell^n，D 模 u 为零，ZeroAp(c=3N) 给 LinkQ；两项乘积分解接 LinkA 得 LinkZ。InvQ 的晶体 cocycle 缺陷以 c=2N 精确版归零，InvU 取 U=f_I(tau)^(-N) f_I(Y) Q，仍须核对实际 twisted defect 方程、周期单位性和 LinkA。
- 验收：I仅逻辑归约完成；II–V 未整体闭合，III/IV 共同局部闭性进一步缩减，H 未无条件证明。下一步 TopBasis 严格基、not_expand、单层 seed、LinkA、twisted defect 以及 GeoOne；独立 Lean 内核重放与第211章证明项隔离仍未完成。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/LatticeApproximationMittagLeffler.lean | 7c83664e4ad4c26122436433fdccfd82623fb3a5 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/DescendRightInverse.lean | 0e8f5279253aab1b92973818dc9fa057cc5235ea |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfExistsMulEqPowSmulOfModLPow.lean | 0809228491e97099b8ff6dc1ffb4bb39daa3549d |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfRightInverseUpToPowModLPow.lean | bf5c9cd4402701c17024cbb0e2e1f84b292b94cf |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/FlatPowDvdPerPowMod.lean | bfbfd16d536d404b2cd7fcbdb4aad9f558ab8237 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinDescentCoefficientsAinfModPow.lean | fce01acd2e6cf9a6843578792b5b8c769745e5fa |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsPowMemSpanCoeffPeriodPow.lean | 99b0ba8d15ff650e6350fa3e2993d819372defcf |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfAdicTopologicalBasisOverBreuilKisin.lean | 665edc809d2340e05b2e2e6d7de23bea1abeb486 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsUnitOfFrobeniusDvdEisensteinPowMul.lean | 69f1398331463989dd0268bf1d8d5cc9cc9821bb |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfUnitBoundedTeichmullerFlatDenominators.lean | c9951935a7df71e903ac3bc7f888857247ae8328 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsAinfLinearRetractionBreuilKisin.lean | 5ee10d639d4fab48b33f3e504c04cb3d8e3d0e5b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/PrimePowDvdTiltUniformizerPowAcrisEventually.lean | f47c6d99ba62687512672cc4f8a57e7ceeff5411 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AcrisFrobeniusMatrixEqZeroOfDvd.lean | daad313ca7f400849587f5933805d73d14b5d674 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/SecUHolds.lean | 00f9f7ed9dabdb5dfad764474e35e3900b1537b2 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/InvQHolds.lean | 200bbdde364216e1ffe92b65f3bfd14c9d9c6836 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/InvUHolds.lean | 744a9abb1a68dd7773bb9e46cdee0659bf932036 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/LinkZHolds.lean | 5766a470d87a1d0cd70db08dd7dcf8893a9707ff |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/CoreUHolds.lean | 66b9d9bf5d776e9601689c51796ef82d13b45ba9 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ZeroAp.lean | ff8aeeb97b15eb5a38a8c9c37d1d905ce14a707c |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/DvdMulEntriesRight.lean | 608dd41ea870301693176240445cf81697eb4cce |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/LinkRec.lean | e7820ab4809f4d649c476bd9af4c85cbdd5d8af5 |

21 个文件全文或关键段读取；LinkQHolds.lean 和 ZeroApHolds.lean 404，不计入，实际分别为 DvdMulEntriesRight.lean 和 ZeroAp.lean。编译环境本轮实测：xelatex 与 latexmk 在 /usr/bin，/mnt/data 无工程，git ls-remote 返回 DNS Could not resolve host: github.com（128）。未取得可验证新 PDF/log，未推送编译产物；未改变既有工作流及定时配置。


## v0.186 — TopBasis、not_expand、有界极点及 LinkA/InvQ（2026-11-25）

基于 v0.185。原第541–548章正文 [f6c7f0c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f6c7f0c83b71a6fd0027961a47e399aa553ddf22)，blob a6ab4701078783a40b31746f9060ccc7ff999f3b，新增9295字符，保留8编号章、145个唯一标签；新增环境配对及内部引用静态检查通过。未新增文件或编号章。

- prop:bk-strict-basis-548：S=W(k)[[X]]，A=W(D)，ell 非零因子、f 在 A/ellA=D 非零因子且为非单位。直接引用有限正则序列关联分次环定理，gr A=(A/mA)[U,V]；模理想基的线性独立给有限组合的逐阶严格性。源使用矩形理想两次归纳及2n精度，正文不重复该经典代数推导，不假定 Ainf Noether。
- thm:bk-topbasis-548：逐阶修正 r_n∈m^n A，每次只取有限支集；c_i=sum a_{n,i} 由 S 完备得出；严格性+分离性给展开唯一，从而线性、Kronecker关系、c_{i0}∘ev=id。J=(ell,E)=(ell,X^degE)，与m拓扑等价，坐标不变。实际 AinfComplete.main 环识别尚待核验。
- prop:bk-not-expand-548：若原 E∈K0[X^ell]，d 为ell正倍数且≥2，pi'=pi+ell 仍为均匀化元；E'(X)=E(X−ell) 的 X^{d−1} 系数 −d ell 非零且 ell∤d−1。实际 NonemptyBreuilKisinDatum 的 hne 由此供给，不假定任意E满足条件。
- prop:bk-coeff-ideal-unit-548：Weierstrass 预备与除法将非单位 g 的 distinguished 因子 P 归约到多项式整除 phi(P)|E^M P；常数项 X 阶比较排除零根，最大模根 r∈(0,1)，扭曲根的所有共轭的 ell 次根模 r^{1/ell}>r，故全为 E 的根。m(X^ell) 无重根并整除 E，Eisenstein 不可约给 E=m(X^ell)，违反 not_expand。结合上轮饱和坐标理想得固定 ell^r∈I；实际 tau 和拓扑基环识别保留。
- lem:bk-frob-integral-548：模 ell 的最大绝对值 R 满足 R^ell≤max(R,1)，故首坐标整；剥离 Teichmuller 首项后除 ell 得同形方程，模幂嵌入保证非齐次项仍整，迭代得全矩阵整。
- prop:bk-bounded-poles-548：phi(tau^N T)=tau^N T A，phi(tau^N T^-1)=A' tau^N T^-1；两次 Frobenius 整性给 Y,Y'∈Ainf，YY'=Y'Y=tau^{2N}I。preframe/Seed 实际存在独立保留；单层晶体/半稳定接口核对，未认定 WSeed 存在。
- prop:bk-linka-548：D=Pi T1−TR，T(R A1−A phi(R))=E_*^N phi(D)−D A1；T可逆故保持原模幂精度。S/ell→Ainf/ell 的单射由非零级数 X^h v 及 f≠0，逐次除 ell 得各模幂单射；Pi Y1−YR=tau^N D。与上轮 LinkRec、ZeroAp 接合，LinkQ/LinkZ 无额外维数损失。
- prop:bk-cocycle-frob-548：对 frame Frobenius/Galois 方程交叉作用并约去T，得 E_*^N eps sigma(A)=sigma(E_*)^N A phi(eps)，Y归一后另两恒等式。实际作用相容及整数固定由标准嵌入识别。
- prop:bk-twisted-defect-548：在 ell 无挠环的局部化中，Q、A0、B 可逆；展开 phi(Q')、phi(eps)、phi(sigma Q)，三个标量恰抵消，得 phi(Q' eps sigma Q)=A0^-1 Q' eps sigma Q A0；减固定标量后乘 A0/A0'，由单射下降得 e0^{2N}D=A0 phi(D) A0'。接 ZeroAp 精确版给 InvQ 缺陷归零；真实 f_A(E)/ell 单位性及周期比较保留。
- GeoOne：实读 WeightOneGeometricRealization，geoOne_holds=geometric_realization_of_weight_one(weight_one_geometric_realization)，后者调用 lefschetz_fixedPoint_finite_etale_correspondence。搜索定位实现 EtaleClopenDescent/LefschetzFixedPointFiniteEtaleCorrespondence；尚未读取其完整证明，不计为已重构。实际几何对应、横截性、Hodge 迹与谱识别须核查。
- 验收：I 仅逻辑归约；II–V 未整体闭合；H 未无条件证明。下一步优先真实 BK 周期、单层 Seed、GeoOne/Lefschetz 及第211章证明项隔离。独立 Lean 内核重放未完成。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/StrictIndepPowOfRegularPair.lean | e43e45ab94f0a73707e102ca07a601313c3a97f6 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsAdicTopologicalBasisOfSpanOfStrict.lean | ac2a6b2a1d914fb2caae29bd46c8f27715fae318 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IdealSpanPrimeVariableBasis.lean | 20695c7fa7433864ab000a9089f19a31a38df091 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrobeniusEquationOfTwistedCocycleDefect.lean | a4e3bfafc682b64fadef30ceada7481d4cdf2d3e |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinPreframeBoundedPoles.lean | df5de96e3c03ba3c37cd081cdf1473f1a79be5ad |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/PowDvdOfEv.lean | e981c853d2d95926c1fb31d95c3f63a1c8b2e9cb |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/NonemptyBreuilKisinDatum.lean | e8ba331c0d81e2332195c26092869033d93e36a3 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrobRowIntegral.lean | 0b4fec77b8c3138e19218d3d43f91cacba63d594 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsOfPowLeOfPowLeSameAdicTopology.lean | 58d89676722de5d81a9fe5ecd0de29a61f11f41f |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrameSemistableBoundedJumps.lean | 2c3fae97c61580219efbce22d3a2b3e56288732c |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsUniformiserEisensteinNotInXPow.lean | b5b9a21925373869d10769b2526398d91e0578d5 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrobeniusIntegralityWittTiltAinf.lean | 2628fc1e239ed70e2b2d54b36605d9c94de3cb39 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinEvWIsUnitInjectiveDvd.lean | f3a09427cdc96e90ff4b1c11583eb676d2e25b31 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrameSemistablePeriods.lean | 6bb692e2d648ccc58ef8f21c134753a2e0e6a9cc |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrameAinfMatrixFrobeniusGaloisEqs.lean | ba053d03dd546b3a5d77959d29439b2ac9a580f4 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/WeightOneGeometricRealization.lean | 4af6c909184001b272f7bfc504eac4606dcda763 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CoeffEqZeroOfRootsContainLthRootsConjugates.lean | 5e56adec77ec4399c887fd6767e8ae7ac853fb22 |

17 个文件全文或关键段读取，LinkAHolds.lean 404 不计入（实际为 PowDvdOfEv.lean）。本轮实测 /usr/bin/xelatex、/usr/bin/latexmk 存在，/mnt/data 无完整工程；git ls-remote 返回 Could not resolve host: github.com，退出码128。未取得新 PDF/log，未推送编译产物；既有工作流及定时配置未改。


## v0.187 — BK 真实周期、单层 Seed 归一与 GeoOne 几何闸门（2026-11-25）

基于 v0.186。原第541–548章正文 [2c3642c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2c3642cfb9054abf75b73a58832e75febeb3377b)，blob c376af4f5bc94b6a2127475786766a0573166a08，新增8896字符，保持8个编号章、154个唯一标签；新增环境配对及引用静态检查通过。未新增文件或编号章。

- prop:bk-lang-unit-548：代数闭倾斜域整数环内先解 a^{ell−1}=omega_0，再解 x^ell−omega_0 x=−b_n；Teichmuller 逐阶修正 eta_{n+1}=eta_n+ell^n[x]，完备性得单位 eta 满足 phi(eta)=omega eta。
- prop:bk-actual-tau-548：标准 ker theta=(xi)=(ev(E))，ev(E)=omega xi；x=[epsilon^{1/ell}]、mu=[epsilon]−1，tau=(x−1)eta，phi(tau)=ev(E)tau=(omega eta)mu。tau 首坐标非零，在 W(C^flat) 可逆；Bcris 中的单位性另依赖真实圆分周期局部化，不以 W 中可逆替代。
- prop:acris-frob-e-unit-548：y=zeta^ell/ell=(ell−1)! gamma_ell(zeta)，Legendre 公式 v_ell((ell^2)!)=ell+1 给 y^ell∈ell A_cris；a=ev(delta(E)) 单位，1+a^{-1}y 由 Jacobson 根基与几何和可逆，故 phi(zeta)=ell(a+y)。Eisenstein 的 delta(E) 模 (ell,X) 为非零常数。实际 LocTied/Fits 和标准环作用同构保留。
- prop:bk-invariant-basis-548：在 Frac(B)^G=K0 下，不变向量的最短关系归一并作 Galois 差得系数固定，故 K0 独立蕴含分式域独立；有限 B 生成性给 d 列构成可逆矩阵。不能只用 B^G=K0；经典晶体张量比较亦可直接提供不变基。
- prop:bk-invariant-frob-548：U^{-1}phi(U) 及逆矩阵均固定；Bcris^G=K0，分别清分母 F=ell^{c1}H、F'=ell^{c'}H^{-1}，FF'=ell^{c1+c'}I。不假定 c'=c1 或跨层统一。源 Core.InvB/InvdR 由 LocTied 等变同构搬运。
- lem:bk-sst-exp-548：k0=v_ell(d!)+kd，i<d 时 v_ell(ell^{k0}/(i!ell^{ki}))≥0；nilpotent M^d=0 的指数有限截断整，kappa(0)=ell^{k0}I。实际 log-zero 矩阵、monodromy、c(g) 与 filtration coboundary 未验收。
- Seed 归一：圆盘上 GX=E^{2N}w、X'G'=E^{2N}w'、XX'=ell^{c2}E^{2N}I、GG'=t^{2N}I、t=mu0 E tau，给 ww'=ell^{c2}mu0^{2N}tau^{2N}I；W=mu0^{-N}w、W'=ell^{-c2}mu0^{-N}w'，WW'=tau^{2N}I。实际 filtration 下降及 X、X'、Z、Z' 的供给未闭合。
- prop:geo-clopen-lef-548：光滑有限型 Z 的积分开闭分支，Y_jk=c1^{-1}Z_j∩c2^{-1}Z_k，有限 etale 限制及 Hodge 直和；迹为对角块和，固定点只在唯一 Y_jj；共轭保持分子分母。积分分支公式仍为输入。
- lem:geo-fixed-local-548：etale 局部参数，det(I−A)≠0 给横截及局部长度1；外幂迹=[t^a]det(I+tA)。不等于全局 Lefschetz 公式；实际 Integral 实现通过有限射影覆盖、约化纤维、Hodge–Cech 对应，调用 ExistsChartLiftOfFiniteCover；真实实现 Field0→FieldLe/YMain/YCmpG/YCmpT/EdgeB/Koszul/Cup，非仅 wrapper。
- GeoOne：实际 Steps（crysStep、jumpStep、phiStep）、KSAll（stdEx、kSEx、kSNice、ksGood、ksCong、KSHodge）、PlanEx；KSHodge 由 HodgeTr、HodgeEig、KSBc、SpecConj、MemOp、OccOf 接合。HodgeTr 需要正则 Hecke 支集、固定点计数和群侧加权计数；HodgeEig 从交错迹非零到同一特征向量需实际谱选择/EigOf，不能只凭非零迹或经典 Lefschetz 公式断言 GeoOne。
- 验收：I仅逻辑归约，II–V未整体闭合，H未无条件证明。第211章反例未完成证明项隔离，TerminalDeps.lean 未运行。下一步只追实际圆盘 filtration、单层修正、Field0 必要假设及 KSHodge 谱读取，不重复现有代数。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrobeniusPeriod.lean | 1744303e5ed3a533a2cef78b377d05a4d22abb07 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AcrisTorsionFreeCompleteFrobeniusProperties.lean | eaf6d2ca7eec348ca99ccae72d5a05061db33a7e |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsCrystallineLatticePeriodsOnDisc.lean | 296c6fafe28cfb4c42cec78414fc497e358ba528 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsSemistableLatticePeriodsAcris.lean | 005ce3c9815eeba6db53f858c64a0434595f9874 |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/LefschetzFixedPointFiniteEtaleCorrespondence.lean | e8dda5d174faa367dd7e786b98a5a68308efc83d |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/GeometricRealizationOfWeightOne.lean | a3966183e2d20f54fc7109a14dcf14979d89d8e1 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsAinfUnitFrobeniusEqMul.lean | 26db9991f6ff6b23937a1bc78735276c6b028dd5 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CrystallineLatticeDiscPeriodDataOfAcrisPeriods.lean | 1dcb4721c0e93143c3a4f8eba5aed2bdc0b0a4fe |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsInvertibleInvariantPeriodMatrixBcris.lean | f5e647bd8deedafc26624d6ef8a7218ded3c2afa |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleCorrespondence.lean | 5e48d68bd19325dec671134153387ad2e5a2f274 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/GeoOneOfParts.lean | 3954be7d48aae14c9c362152bdb3fffdb968fa05 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/KsHodgeOfGeo.lean | a7d61d0d4c186d70c262692c7344dacc013c7d83 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/HodgeTraceOfLefschetzAndGroupSide.lean | 65c990e6ffacb42c8d79f1628f3cedb04e316d2f |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleIntegral.lean | 9667312963099c67e466867e2db55d65d9bd853c |
| AbelianVarietyTheory/Proofs/SatakeParameters/ExistsChartLiftOfFiniteCover.lean | baed353857f8ee58a5072bfce6a81c2892799403 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PHodgeEig.lean | fade68b09464cf4ee9663d1bb19e7ea34c3f5e33 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PHodgeTr.lean | a8f89a2e09d504cae011cd0ec714a27fe06b94d3 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PKSHodge.lean | d260f4d4d933344b3439e4c8258342ceee55228b |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/ExistsChartLiftOfFiniteCover.lean | aa898cb3ce99a811c8b03688d252f5a23a259f1b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/EcoefQNormLe.lean | c803cfeeb012597ede13e8c63ff6ce669491a274 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableSeedOfAcrisPeriods.lean | 66e76fc194a2969d964bc91fd3c7844e1590b060 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinPeriodIsUnitWittTiltAndNeZero.lean | 6d8ce8f4e831186b5f73bbb03baadbfd9e9de04b |
| AbelianVarietyTheory/CrystallinePeriods/CrisLoc.lean | 0ce231d3238941d8f66829d7104ce90beecb1386 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFrobeniusMatrixCrystallineModuleOverWitt.lean | dcbeb8671465d79ea2b7e1e8b614e5b011b564a0 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/PeriodRingCoreCrystallineDeRhamInvariants.lean | ad807882d99e97567e355db64f2bb0ce94cf6552 |

25 个不同文件的全文或关键段读取。当前容器实际检查：xelatex/latexmk 均在 /usr/bin，/mnt/data 无完整工程，git ls-remote 因 github.com DNS 失败退出128。实际工作流 grh-closure-tex.yml blob f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e，push 路径匹配，matrix 编译 main 与 closure-main，但权限 contents: read，仅上传 Actions artifact，不提交 PDF 至 main。连接器 commit workflow 查询仅支持 PR 触发运行；无法由该查询证明 push 编译成败。本轮没有取得最新 PDF/log，未推送编译产物，不修改工作流或既有定时配置。


## v0.188 — 单层 filtration 修正、圆盘下降及共同谱提取（2026-11-25）

基于 v0.187。原第541–548章正文 [b136302](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b136302af9dbfe4bb6d52a1dd0a288d7993e6052)，blob 993a966ce2b4789060cd46bd9e0c5f48967be2dc，新增8244字符，保持8编号章、163个唯一标签；新增环境配对与内部引用静态检查通过。未新增文件或编号章。

- prop:bk-root-lift-548：在 S[1/ell]/(E^n) 用特征零可分性、Bezout 及幂零理想简单根 Hensel 提升，取共同分母 m 给 q≡ell^m X mod E、E^n|P_{ell^m}(q)。两棱柱映射在 Witt 常数和模 I 一致、简单根导数可逆时由唯一性得 mod I^n 同余，清分母回整环。实际截面及映射相容仍须核对，不从同一多项式直接断言同余。
- prop:bk-pid-lattice-548：S 是二维正则局部 UFD，反演 ell 后为至多一维 Noether UFD，故 PID。满秩子模 L=YR^m+E^nR^d 的基给三项矩阵恒等式；对 Q_b,R_b,Q'_b,X'_b 取共同分母 h，c=2h；不把 S 本身当 PID，也不宣称跨层统一。
- prop:bk-modif-fil-548：输入 UC beta=I、U 的下界 −N、UC 各列 k_i、beta 各行 −k_i；s−ell^h C∈Fil^{2N}，Y=s diag(E^{N−k_i})，由 X=YQ+E^{2N}R_0 得 UX∈Fil^N；由 X'Y=E^{2N}Q' 得 ell^h X'C 各列至少 N+k_i，再以 U'=C beta 得 X'U'∈Fil^N。ell 在 BdR+ 为单位。有限带 filtration 不变列生成性须由真实比较供给。
- prop:bk-prism-nopole-548：商 B/(f(E)^{2N}) 中 g(X)=g(s)DVg(Q)，ell^a g(s)=ell^a f(s)，ell^cf(s)D=f(X)f(Q')，f(X')f(X)=0；故 ell^{a+c} f(X')g(X)=0，得到无极点整除。a 仅对固定 f,g 的有限矩阵项统一。
- prop:bk-period-integral-fil-548：标准圆分周期局部化识别下先取 N0 清有限矩阵的 t 分母，N≥N0；Z=t^N U、Z'=t^N U' 在 Acris，乘积/Frobenius/Galois 等式由单射下降；UX、X'U'∈Fil^N 给 ZX、X'Z'∈Fil^{2N}。真实局部化及比较映射仍须识别；不可提高 N 后沿用旧 X 的 2N 字段。
- prop:bk-disc-fil-548：固定 m 的统一 h 由 C.j_cris.bdd(m)，y=s_r+ell^r z_r，取 a_r∈A 代表 ell^h j(z_r) mod Fil^m，得 ell^h s_r+ell^r a_r=E^m w_r；gamma 与 psi 在 A0 一致，范数误差≤2 ell^{-r}。主理想 E^mD 闭则下降，再除单位 ell^h。闭像来自真实范数等式 ||Ev||=rho_0^{degE}||v||，不能由连续性直接推出。实际范数、gamma 有界性及统一 h 未验收。
- thm:geo-joint-projector-548：W_b=sum_w T_bw im u_b，词上交换性给 W_b 上交换；伴随标量的有限维交换代数 D⊂C×prod End(W_b)，字符 chi 的 Artin 局部分解幂等元 e，chi(e)=1，局部极大理想幂零。用有限词多项式 s 表示 e；若 s(T_b)u_b≠0，则 e_b W_b 非零，交换幂零族的共同特征向量具有指定 theta。J 可无限，D 有限维。目标谱不存在时全部 e_b 可为零，故实际 PHodgeEig 非零性是独立义务。
- lem:geo-hodge-coeff-548：逐点多项式恒等式、h 单射、c≠0 给 h(i)≤d 且 t_{h(i)}=(-1)^{h(i)}c；交错迹非零至少一非零算子，接共同谱投影。HExpInj、GroupTop 的非零 c、SpecConj、OccOf 仍待验收；PUnifBound 的统一阈值由有限嵌入置换、有限索引与至多两种 Hodge 指数向量取得。
- II/V 复核原第701–708章 blob f5e1f733b4d0977c3c183ce9705e36a27a8e03a5：Wire4F 的实际选择/统一常数已在原章，arithClause_rec、hd、MainX、FamilyAllConditions 及真实评价四项仍待证明；本轮未修改该章，不将局部周期/谱论计作 II/V 解析闭合。FoldOK、FinXC、LinkDIVt 的真实对象与统一估计保留。
- 验收：I仅逻辑归约，II–V 未整体闭合，H 未无条件证明。第211章证明项隔离与独立 Lean 内核重放仍未完成。下一步仅查圆盘实际范数、有界延拓、Seed 到 WSeed、GroupTop 非零谱及 II/V 共同估计，禁止把假设包装当完成。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AcrisFilDvdEisensteinPowOnDisc.lean | de38de77c26c8fcc4f90bbab6a8bd918073540b1 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsModificationOfFiltration.lean | 3278237a177b5597c0e8b7f2d52762becd6f8351 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBdRPlusLatticeGeneratorsDdR.lean | 105d56984536fa811e74678a3925d23c40c2a050 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BcrisPeriodMatrixOverAcris.lean | aee601de785432f607b94c568fdc68fe509aa873 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PEigOf.lean | 9a1f769f15c5e6a5ec8164e7e9baee0955ad18c5 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PCoeffOcc.lean | 0de0c7c6b016c4908f43adde02ebe9c1fdc4573b |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/PUnifBound.lean | 606d140f2437ba5ed93ebe1dfccd386c4f95cb20 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinEisensteinLatticeBasis.lean | d7e995e84373962506074eaa3c851ba0fb75ebbc |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinChangeOfBasisNoPoleAtE.lean | a0d96e8a370c1572199e12de1996f356665a471f |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinLiftCompatibleBdRPrisms.lean | d79f1a7309887bd54c4bb434d80a1bc228b2639f |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/ProjectiveAutomorphicHecke/PProjOne.lean | 16b20806f1ac8d8097e95c843617b53ffec40953 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsApproxRootEisensteinAwayPrime.lean | a6d846cf0298c0624ee655a8274d3d42fb07c886 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsPrincipalIdealRingWittPowerSeriesAwayPrime.lean | 921b2713172cce7cd65705b8723d9e9ce40c3e90 |

13 个不同源文件全文或关键段读取。本轮实际运行容器检查：xelatex/latexmk 存在、/mnt/data 无工程，git ls-remote 因 DNS Could not resolve host: github.com 退出128。工作流 grh-closure-tex.yml 仍为 contents: read、push 后编译两个入口并上传 artifact；仓库 PDF 搜索无结果，不能认定不存在所有二进制文件，但未找到可安全覆盖路径。遵守不增文件，本轮未创建二进制文件或改动工作流，未取得可验证 PDF/log。既有定时任务未修改。


## v0.189 — 圆盘范数、WSeed 高度与 II/V 共同除法数值主界（2026-11-25）

基于 v0.188。原第541–548章 [fe87b8f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fe87b8fa7ca01baef8abf7eb0157b0f90db3c50d)，blob 919137604e40849c1a0b2533d9c7dbacf96f710b，新增7126字符，8个编号章、171个唯一标签；原第701–708章 [eca9b17](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/eca9b173e24ef4e85bc30b542977cd6466b81d0f)，blob 627be0f0d7b9ea5b6e1cd86f8d188aee85de1063，新增3558字符，8个编号章、157个唯一标签。两个原章新增环境配对、内部引用及标签静态检查通过；总新增10684字符、9项主要数学桥。不新增文件或编号章。

- prop:bk-disc-topbasis-548：实际 gauge 球由 ell^{a-k} X^b 的加权单项式在整环上生成；S 线性坐标保持球，收缩延拓。J 进误差在圆盘趋零，利用稠密性与超度量得 c0 系数族、展开及 sup 范数等式；任意趋零族可重组，不预设圆盘整环。
- prop:bk-disc-gauss-548：标量 gauge 与加权 Gauss 范数由生成球下界、截断尾项 ell^k rho^m 上界一致。经典 Gauss 乘法性给 ||E||=rho^{deg E}（包括临界半径），坐标展开得 ||Ey||=rho^{deg E}||y||，ell 同理。主理想闭、Ainf 注入及半径限制单射得出；定量小范数蕴含 J^n 仍须核验。
- prop:bk-disc-div-restrict-548：标量 Weierstrass 唯一余式在小圆盘整除时为零，逐坐标商的范数受固定倍数控制，趋零重组；迭代消去 E 得 E^m 整除上升。
- prop:bk-acris-disc-map-548：rho0 时 theta 核范数≤ell^{-1}，除幂生成元 ||x^n/n!||≤ell^{-n+v_ell(n!)}≤1，单位球闭，ell 进 Cauchy 在圆盘收敛，延拓有界映射 gamma。接 v0.188 的圆盘 filtration 下降，gamma 及闭性已补；真实 Core.j_cris.bdd(m) 的统一分母和实际同构字段仍保留。
- prop:bk-wseed-closed-548：V=det(W')adj(W)，VW=tau^{2Nd}I；有限坐标组合 Phi 得 Phi V L=ell^r id，J=ell^{-r}Phi V 连续左逆。LJ 的不动点集即像，故闭；整格为 ell 进闭且 ell 饱和的 S 子模。实际 WSeed 存在独立保留。
- prop:bk-height-det-548：对 YS'=ell^k tau^M I 与 phi(Y)=Y ev(A0) 取行列式及 Frobenius，再用 tau^{Md} 的有限坐标组合得 det A0|ell^{kd+r} E^{Md}；Y 首坐标行列式非零给 ell∤det A0，消去素元 ell，取 A0'=(E^{Md}/det A0)adj(A0)。单层高度依赖维数，不宣称跨层统一。
- prop:bk-wseed-pre-548：Wj(Z)=i_A(Y)，FixFlat 固定标量圆盘，W 的 Galois 公式经 Z 及 i_A 单射下降；T=tau^{-N}Y 得预标架，B=E^b A0、B'=E^{2N}A0'，高度 N+b。初始 Y1,Z1、有理列识别、趋零族、Frobenius 稳定和 Z 可逆的实际供给仍待核查。
- lem:arith-exp-threshold-708：n=ceil((e+1)/eps)，由指数正项级数和 c n!≤x 得 c x^e≤exp(x^eps)，同一上界即可统一阈值。
- prop:arith-q-constant-708：实际 main_rec、errB_rec、fo_le_pol 给 B≤16P^4 b+256P^9 b+2ce P^5 b≤(272+2ce)P^9 b≤b²。28 log|G|≤112P^5 b≤b²，x^CH≤b，Q=max(1,B+x^CH b+28log|G|)≤3b²；72fr≤b²≤b^6，故 24frQ≤b^8≤min(g0,g1)。若实际 bPol_le 仅给较弱的 K0P^9≤x^{9(max(Ct,5)+3)+1}，直接使用，不假定更强 P 界。真实 levelThree、error_bound_closed_numbers、FDef、SizesAt、DGamSize 及 arithmetic_fixed_scale 仍须验收。
- ArithClauseRec 实际选择 C0、ce、x0F、lambda0=log|G|、Sw、C1、dgOf 与逐字 H；arithAt_rec 使用 s=1,cG=2,c13=Ce；dg 的对数界由 DGamSize，不由有限最小公倍数自动推出。保留 BigX、两个阶乘、3+|Cc| 的全部阈值。与原 Wire4F 接合，不重证数值代数，不把 q_rec 估计当成实际 ArithAt 的全部字段。
- 五板块：I 仅逻辑归约；II/V 实际数值链推进，FoldOK/FinXC/LinkDIVt、MainX 和几何周期仍未整体闭合；III/IV 实际圆盘与有限高度桥推进，Seed、GeoOne、Row0b、VWin 未整体闭合；H 未无条件证明。独立 Lean 内核重放、第211章证明项隔离未完成。

### 固定上游实际读取（完整路径相对于仓库根目录）

| 路径 | blob |
|---|---|
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/EisensteinDivClosedDiscOfTopBasis.lean | 6f43e33685f6c538aa9dfc1f55134908fe2e6eb5 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ClosedDiscToDiscInjectiveOfAdicBasis.lean | 0aecd06bbce6be2102cef908cccddcc191cf4987 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinBasisOfSemistablePeriods.lean | d12e150b3d098c00f7ea8b933bab96f97f1a33ff |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/NormEisensteinMulClosedDiscEqRpow.lean | d953c52faf7b6f98a195ef813a0c880056afd813 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ClosedDiscCoefficientsTopologicallyFree.lean | a9c64b3c6b3d0a729905b323bcc2933b39c8789c |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFiniteHeightBreuilKisinLatticeSemistable.lean | 41fb0f9a5ef8835cf1d6c18fe5b9d145fd59df06 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodsGaloisFixingFlat.lean | e965f5add0af7bcfd7d0ca2c083cbfd9516c4991 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/EisensteinDvdOfDvdRestrictClosedDisc.lean | 23f51593bec6135e09103de43fd4142c03391768 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsAcrisRingHomBounded.lean | 5816865e51296f9a4b3ad70a68168e5f475cdda5 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsTopologicalBasisCoeffDiscExtension.lean | 6c1808ee91672b9f8d1297f4c00ea8048f8545b6 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableSeedModuleLAdicClosed.lean | 9d6f4d46647a0eff51f96e8297390889a28352bf |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinSeedDiscNormBounds.lean | fbbb548bde86aecfbd17c1d6ba399a66c9d56159 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodPowDvdByBasisAinf.lean | 34cb7c5f19c9769aed2e6a275133177b950beed0 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFrobeniusMatrixMulEqEPowOfPeriod.lean | 8ceeb178f73a53b8274162e1b812a767ded1c85c |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ClosedDiscTopologicalBasisExpansion.lean | 6de9b7083c0feb7bda326865ab03469fb8c7bac7 |
| src/Formalism/LocalToGlobal/Divisibility/ArithClauseRec.lean | bfc4004928cfcb5de850368628abc9642c5c1d04 |
| src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean | 6530fe0d24df3accbbb9470368f5bebe8ff9babf |

17个不同文件全文或关键段；404的三个猜测路径不计入。当前容器实际检查 xelatex/latexmk 存在，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com，退出128。既有 Actions 工作流不变，仅上传 artifacts；未取得本轮 PDF/log，不能认定编译通过或产物已推送。既有定时配置未改。下一轮优先真实 Core.j_cris.bdd、初始有理列与趋零族、II/V 的 boundBR 与 arithmetic_fixed_scale、全局证明项审计；不重复本轮内容。


## v0.190 — WSeed 有理列、统一半径递推及 ArithAt 六字段（2026-11-25）

基于 v0.189。原第541–548章正文 [e6d1d34](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e6d1d34d8dacb01be269485fbcc1e4a6343aa9d8)，系数范围订正 [5ae720f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5ae720f80857ab56255734c96d46ffc873bf5e0f)，实际递推 [5039cb6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5039cb67bcb04bdc169862cf3fed159310a02169)，明确非零因子前提 [62b46f6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/62b46f6f6c4d36c5a347760ce6ce7cc86e6019c7)，最终 blob b1d1282213480c0224953fc1c5c9e29405983ee6，新增正文块6973+1372字符及两处文字订正，180个唯一标签，保持8编号章。原第701–708章 [ca6faa8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ca6faa8a225099ffd337254882525cdefcd25f1c)，blob ad93936eb6e61c7ae0f3f89902d5f26f8a876889，新增3695字符，161个唯一标签，保持8编号章。合计正文块12040字符（不含订正、分隔换行），11项主要数学桥；新增环境及引用检查通过，不增文件或编号章。

- lem:bk-disc-small-adic-548：rho 圆盘范数≤(1/2)ell^{-n}rho^{degE*n} 时逐坐标前 degE*n 系数皆在 ell^n W(k)，故坐标在 (ell^n,X^{degE*n})⊂J^n；拓扑基有限逼近给 A 的 J^n 成员。补足 v0.189 的小范数到 J 进趋零。
- prop:bk-rational-intersection-548：i_A(x)j(g)=i_A(y)j(f)，y,g 非零；选 c_i0(y)≠0，交叉相乘、标量圆盘整环消去 g，坐标分离得 ev(delta)x=ev(a)y。只证实际分式相交，不主张任意线性无交。
- prop:bk-wseed-rational-columns-548：对 Wj(Z1)=i_A(Y1) 与 Wj(x)=i_A(y) 用伴随矩阵，逐列分式相交后取非零分母积，消 det Y1 得 ev(delta)y=Y1 ev(c)。初始 Y1,Z1 仍是独立输入。
- prop:bk-disc-phi-unit-548：phi(E)=E^ell+ell v，|| (ell v)^{-1}E^ell ||=ell^{1-ell} 的上界<1；几何级数给单位。Frobenius 的 gauge 收缩延拓及 j Psi=Phi j 由稠密性，原 WSeed 方程右乘 phi(X) 得 a Phi(W)=W j(H)，a=ell^{c1+c2}phi(E)^N 为单位，H=X'F phi(X)，格的 Frobenius 稳定由显式原像 a^{-1}H Psi(x)。
- thm:bk-disc-phi-bounded-548：r_n=rho0^{ell^{-n}}，逐行系数 J 进趋零与 V_i 圆盘趋零给 Z_j 的趋零；除 E^h 得提升及 C_n≤C prod r_a^{-degE*h}≤C rho0^{-degE*h/(ell−1)}，共同 ell^k 缩放后所有半径范数≤1。逐坐标系数令 r_n→1 得 S 整性；重组及小范数引理给共同分母和 J 进趋零。
- prop:bk-null-descent-548：先固定目标 J^N，n=degE*N，再用 det Y 的模 ell^n 有界分母得 m，最后取 L≥m+n；施加 c_i0 后 X^m sigma∈(ell,X)^L+ell^n S，逐系数 j<n 得 sigma∈(ell,X)^n⊂J^N。已订正 j<n，避免只覆盖目标 N 的部分系数；不循环选参。
- prop:bk-wseed-z-unit-548：det Z 整除 ell^{kd}c_i(tau^{2Nd})；有限坐标组合及 ell 可逆给 det Z 单位。若 v_i=Yev(sigma_i) 且有真实趋零族，则 S'=sum ev(sigma_i)b_i，YS'=ell^k tau^{2N}I；接此前有限高度和 preframe。
- prop:bk-wseed-coeff-recurrence-548：在明确 tau 非零因子条件下，a Phi(W)=Wj(H)、WW'=tau^{2N}I 给 j(H)Phi(W')=a E^{2N}W'；作用连续坐标 L_j，再消单位 a 得 sum_i Phi(V_i)ev(c_j(phi(b_i)))=E^{2N}V_j。逐行 J 进趋零来自 TopBasis；V_i=Wj(c_i(W')) 趋零。由共同缩放 v_i、Z_i=ell^k c_i(W') 得 Wj(Z_i)=i_A(v_i)、sum_i v_i b_i=ell^k tau^{2N}I；整环完备与注入识别。实际圆盘非零因子/整环、初始 WSeed、Y1,Z1、Core.j_cris.bdd 保留，不将条件式桥计为无条件供给。
- prop:arith-fixed-reindex-708：e_J、e_Z 两个不同列等价均换元至 1..m；ZscFix3 将 Ch 损失移入 l6m 且 l6u=0，eig6 与 l3 主项按实际固定尺度为等式。
- prop:arith-error-budget-708：U=x^eps(B0+Nc)，El3=mC l3u≤CmU，E1 和为 CmU，E2 和≤(c13+cD)mU，LG≤cGmU，1≤mU；ce≥2C+cG+c13+cD+1 吸收全部误差。两个 C 来源不同。
- prop:arith-six-fields-708：在实际数值记录下逐项组装 eig6、hG0、l3、q、la_le、C0≥28，Q=max(1,B+hh+28la)，de=8fr/min g_i，3deQ≤1 由宿主界。真实 boundBR 定义经源搜索复核，等于 sum l3 +2FoOfR+LG+sum(E1+E2)+1；前两命题给 boundBR_le_closed 的主项及误差接合。ArithAt 是数值六字段，不是整除定理；DivisionInputsWithoutNorm.ofRows 仍需要 Nu_lat、sg_fin、Xc/X0单位、ch、hn、nP、CBData、nKcb、h11、dg_pos/dvd 等真实输入。numFacts_rec 的底层界、hd 与实际整除后续未验收。
- 终端审计：回读既有 audit/TerminalDeps.lean blob 3727dd2674bc5429a759dc19f80bb84dd8cea1a0，确认五根、类型/定义/定理/opaque、归纳元数据与 recursor、未解析项和 #print axioms。未运行，不存在本轮 proof-term 输出。第211章 SchwartzBruhatConvergence 反例仍未隔离；零文本命中不构成隔离证明。
- 五板块：I 仅逻辑归约；II/V 的 ArithAt 数值接合推进，FoldOK、FinXC、LinkDIVt、MainX 及真实行列供给未闭；III/IV 的 WSeed 递推与有限高度桥推进，Seed 实际存在、GeoOne、Row0b、VWin 未闭。H 未无条件证明。

### 固定上游实际读取（完整路径相对于仓库根目录）

| 路径 | blob |
|---|---|
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodsRationalInColumns.lean | a6aeeb7595013c5caa48a4bf48ffbd6aec0f0ed9 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBoundedSemistablePeriodsNullFamily.lean | 631ecca1063f11f08b43607d1b2d58952caf9891 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/NullPowerSeriesOfNullAinfMul.lean | e069fc38a85cc20e8565a53030c9bfbbe7b5dd5e |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodSpanFrobeniusStable.lean | 41ca61197d4f6790ab380ca6049fe4391c5260d8 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableDiscPeriodBasisIsUnit.lean | e6069f8f19adf66df8966c8bdc411e9e79e6be83 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsClosedDiscExtensionOfPowDvd.lean | 40c3beb30f68b85c5ea07a50266dd0b71d871ae4 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfClosedDiscLinearDisjointOverPowerSeries.lean | bcaef1cbeb58608b04c56c1d37963f0cc731834c |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsUnitClosedDiscFrobeniusEisenstein.lean | f18085ef20045e7c78fb64019ed8dae75b2ae827 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBoundedOfPhiEquationDisc.lean | 3e28b13aed93abc4b72b56e3c37106586b3cc3ea |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrobeniusMatrixRelationDiscrete.lean | a854470a02bf4b6a7559bf385c864bfd57796783 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsPhiContractionDiscStep.lean | 12ca103b0d39dbca930df62f5e8fa3957428f751 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBaseEqOfClosedDiscExtendsNormLeOne.lean | 5c9e0bc872c55ce7853928a98490bf104e7038c1 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/MemBreuilKisinIdealPowOfNormLe.lean | 5a9ac49b7ee88e20be119d5240c68fc527a81468 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableDiscCoefficientRecurrence.lean | e9dab58de33db12ee0e1969e85a2a302dd1dd74a |
| src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean | 6530fe0d24df3accbbb9470368f5bebe8ff9babf |
| src/Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEightAlt.lean | c4befccf190b1a8bf7a95a197e44ebaf803650ed |
| src/Formalism/LocalToGlobal/Divisibility/DivisionHeightBoundStatement.lean | 9a65905721974e6b41a5c0c4e85e116a297f576c |

17 个不同上游文件全文或关键段读取，另回读已有 TerminalDeps 脚本。实际容器命令确认 /usr/bin/xelatex、/usr/bin/latexmk 存在，command -v lean 无输出，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com，退出128。未取得实际 PDF/log，未推送编译产物，不改既有工作流或定时配置。下一轮优先真实初始周期列、圆盘非零因子、Core.j_cris.bdd、逐字 h11/hd 与 GeoOne 供给，避免重做本轮代数。 


## v0.191 — 圆盘整环、初始周期列、残余核投影及 h11（2026-11-25）

基于 v0.190。第541–548章正文 [893878f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/893878fee21aa9a062f11c93daf7f367e39478b1)，新增5591字符，核投影补写 [ebdb6f2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ebdb6f2fe7dcbe9d2844fc5ff297943015cea9bf)，新增1778字符，最终 blob ac1b0337d88ba96d2567479d975eb4648c85dbae、187个唯一标签、8编号章。第701–708章 [817b86e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/817b86e4280e2cf12e3fa4d875c0ae869187b660)，新增3070字符，blob 4b870c833a2e9c640a7e9eab00bb84895dbf33a2、164个唯一标签、8编号章。总新增正文块10439字符、8项主要数学桥；新增环境配对和内部引用静态检查通过。无新增文件或编号章。

- prop:bk-disc-domain-548：取 |f|^t=rho，N_rho(sum ell^i[a_i])=max ell^{-i}|a_i|^t，直接引用 Witt–Gauss 乘法性及超度量性；实际核读两性质的证明体。普通 Witt 坐标为 a_i^{ell^i}。生成球给 N≤gauge；任取 s>N/rho，用 |a_i|^t≤rho^b≤s ell^i、估值环整除及有限截断尾项得到 rho*gauge≤N。局部化和完备化保留 rho²||x||||y||≤||xy||，故圆盘整环、非零主理想闭。前轮 WSeed 递推的 tau 非零因子由实际标准环识别及注入取得，不再独立假定。
- prop:bk-initial-cols-548：若 v_i 列在 Frac(A)^d 张成真空间，清分母得非零行 u 消去全部 v_i；对实际 J 进求和 sum v_i b_i=ell^k tau^{2N}I 作用 u 得矛盾。取 d 个独立列并配对 Z_i 即得 det Y1≠0、Wj(Z1)=i_A(Y1)。初始列由 WSeed 的同一有界趋零族供给，不再独立存在性假设；det 非零不等于 Witt 单位。
- prop:bk-init-frob-rational-548：由 a Phi(W)=Wj(H) 与 Wj(Z1)=i_A(Y1)，逐列 phi(Y1) 属真实周期整格，再用前轮有理列取共同 delta、A1，ev(delta)phi(Y1)=Y1 ev(A1)。FixFlat 固定标量圆盘时原 Galois 公式亦经注入下降。
- prop:bk-oe-saturated-lattice-548：O 为 ell-DVR 且 ell 饱和，F_O=Frac(O)，L=Y1 F_O^d∩R^d；det Y1=ell^c u、伴随矩阵及 F_O∩R=O 给 Y1O^d⊂L⊂ell^{-c}Y1O^d。直接引用 PID 子模自由定理得基 Y'、ell^c Y'=Y1 P。若 Y'w∈ell R^d，ell^{-1}Y'w∈L，故 w∈ell O^d。真实 O 环识别、稳定与单位分解仍须保持实际源字段。
- prop:bk-sat-frob-unit-gate-548：L 的 Frobenius 稳定由有理初始方程及 O 稳定得到，phi(Y')=Y'B，行列式比较赋值给 B 在 R 中单位。若残余 Y' 奇异，必须先从扩张域核下降至 O/ell 的非零向量；提升后与格饱和矛盾。未从 O 饱和直接声称 Y' 在 R 可逆。
- prop:bk-kernel-two-copy-548：用标准基像选商空间补，核投影 Q 的 I0 行为单位对应行、其余列为零；A phi(Q) 像等于 ker Y，得 Q=A phi(Q)Lambda、QA phi(Q)=A phi(Q)。形状给两复制 Q2Q1=Q2；FixFlat 的半线性方程给 g(Q)=Q；差恒等式 Q1−Q2=(1−Q2)A_T(Q1^[ell]−Q2^[ell])i1(Lambda)，逐项差满足 Delta_j=sum c_ij Delta_i^ell。实际 TiltInvariantMemReductionOfFrobeniusEquation 还依赖 exists_fixFlat_of_tilt_maps_agree 与 descent_of_points_killed_alt；已定位但未读二者证明体，不能认定残余域下降完成。
- prop:arith-local-lift-exponent-708：真实 cutZ、delZ 的局部满格在 hOk/blockHyp_lift 下由 lift_lattices 供给；引用 DVR 初等因子，最小指数 J_y=max(0,max_i(−a_i))，取 Jn=JJW=ramw*JJ，固定尺度 J0=JJ 给 h11。实际 Wire4F 的同一 Pk、toSub2、mu、Tw 与反身性相容已经定位，未以任意子模替代满格。
- prop:arith-twisted-eta-708：D0>0，InEta 给 sum lw etaJW≤bd D0；DG|dg，素位赋值单调与归一化主理想范数公式 sum lw vw(n)=log n 给 sum lw eta/D0≤bd+log dg+log s，亦得 LG 界。jw_le 与最小指数 h11 接合为 biv_def。实际 dgOf 及 DGamSize 的对数界不以任意乘积替换。InpAtOf 先 inEta3_num，再从 hd/RowsU 取得列链、T/hF、X0、hn/nP、CBData/nKcb、Xc、Nu 格，依次 ofRows→toDef→toDivInputs0R，兼容数据必须同一 I/HEq。hd 真实供给未验收，numFacts_rec 亦只定位其底层界。
- 五板块：I仅逻辑归约；II/V 局部 h11 与 eta 界推进，真实 hDIV、InEta、hd/RowsU、FoldOK、MainX、LinkDIVt 未闭；III/IV 圆盘非零因子、初始列与核投影方程推进，WSeed 实际比较、残余域下降、Core.j_cris.bdd、GeoOne、Row0b、VWin 未闭。终端 H 未获无条件证明。第211章反例 proof-term 隔离未完成；不以本轮局部桥替代全局内核审计。

### 固定上游实际读取（完整路径相对于仓库根目录）

| 路径 | blob |
|---|---|
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFiniteHeightBreuilKisinLatticeSemistable.lean | 41fb0f9a5ef8835cf1d6c18fe5b9d145fd59df06 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinAinfDiscIsDomainNormBounds.lean | 6da87840bcee415467848598c7068486c3c4ee4c |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodPowDvdByBasisAinf.lean | 34cb7c5f19c9769aed2e6a275133177b950beed0 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsGaussNormAinfDisc.lean | df8a613eca789eb351af50cd3d154849d9c12ef5 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsDomainClosedDiscGaugeCompletionOfEquivNorm.lean | 7c4feaba3646e428bfc1117653020f0306fb0051 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodFrobeniusRationalOverKisinRing.lean | 3e1a133ae729d87c90df9c85721ca0ec819054ec |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsUnitSaturatedBasisEtaleLattice.lean | af2f89e4a0d29a9a255878345990eb4391b2a6f9 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsIntegralWittLatticeBasis.lean | 6f9b0a22fabc20f3ead64a8c319422ee3e598257 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/AinfClosedMembershipLimit.lean | e8cf649e6e1a06b701ae0e635adb788005dd1438 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsGaussNormExtensionAcris.lean | 188638faa6b4842bdebcb26e990f73f1c632796b |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IntegralElementsUnitFactorization.lean | 3a655e7fc10fa4e3c3cfa2083c1926e3b4298000 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CrystallineLatticeFrobeniusRationalColumns.lean | 77abef31ae803f38d15f24cfbd2580b63f83b82e |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/WittVectorGaussNormMul.lean | 68602ea8a6fbb8a552b913e4fbc8dd848e7a831f |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/WittVectorGaussNormUltrametric.lean | 2f5231e4bdfc2357c884965af4de95014009d128 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsUnitOfSaturated.lean | ae2df62dc550ffa7f71213b09696f1b10d7e50db |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsKernelVectorMemOEOfFrobeniusStableStatement.lean | affddbe1ef92d051015d6f9c0b9bcc1ca58aa8e3 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsKernelVectorMemOEOfFrobeniusStable.lean | 8f231f48aa351bbe3c729150e5127cb907a5bdfa |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TiltInvariantMemReductionOfFrobeniusEquation.lean | e55ab1726359f2e190b06d746eb9179d6284f91f |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/EchelonProjectorKernelFrobenius.lean | 54f0e7c19b7588482a6cfd02f904855e93ff98a1 |
| src/Formalism/LocalToGlobal/Divisibility/LinkDef.lean | 034514ac54b707f2dcfa56592be79f3a0ce6999f |
| src/Formalism/LocalToGlobal/InpAtOf.lean | 9fbd2e8ef03d22b9db60fe8f079b867f0bf0abd1 |
| src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean | 6530fe0d24df3accbbb9470368f5bebe8ff9babf |
| src/Formalism/LocalToGlobal/Wire4F.lean | b758ac9aa872b336c778f9a12c9924e0178217b4 |

23个不同上游文件全文或关键段（含一个 Statement 文件）。本轮实际容器检查：/usr/bin/xelatex、/usr/bin/latexmk 存在，lean 无路径，/mnt/data 无工程，git ls-remote DNS Could not resolve host: github.com，退出128。回读既有 grh-closure-tex.yml blob f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e，push 路径匹配、contents:read、仅上传 artifacts；可用连接器 workflow 查询仅覆盖 PR 触发，不能用空列表判断 push 编译。未取得 PDF/log，未提交编译产物；未改工作流、定时配置。下一轮优先实际残余域 descent 两个定理、Core.j_cris.bdd、hd/RowsU 及 GeoOne，禁止重复已重构代数。


## v0.192 — 完备估值点下降、FixFlat 共轭与 RowsU 实际高度链（2026-11-25）

基于 v0.191。原第541–548章正文 [49a5b01](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/49a5b01ffceea6cd82769b463ebe647c6cdcdf49)，blob ba71394f66d5e677c6b62a13357db55c36a56caa，新增7808字符、194个唯一标签、8编号章。原第701–708章 [9170332](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9170332062c60fa33eac661823c64b654f0a93e5)，blob a3086d92690267878ecc1fbbde87c264d492e6ff，新增3921字符、168个唯一标签、8编号章。共11729字符、9项主要证明桥；新增环境配对和内部引用检查通过。不新增文件或编号章。

- lem:bk-perfect-completion-548：V 完美估值整环，非零非单位 u。C=lim V/u^n，消去 u^n 给 C/u^nC=V/u^nV。非零 z 选 z mod u^n 非零，z=a+u^{n+1}b，估值全序给 u^n=ac，故 z=a(1+ucb)；后者单位。由非零 u 幂与此表示给整环、估值比较、完备分离。完美性由 u^{ell n} 逼近取 ell 次根，根族 Cauchy；无需 V 原先分离或秩一。
- prop:bk-valuation-powers-548：u 非零因子、Jacobson 根基；令 T=R[1/(ux)]、v=u^M、S=R[v/x] 的像。若 u 非单位，取包含 u 的极大理想下的极小素理想，避开非零因子；引用估值环支配定理，代数闭包估值环完美，完备化后 x|u^M 但 x 被点杀掉，矛盾。于是 u 单位，1=uP(v/x)，q=1-uP、q0 单位。清分母、消 u 得 x^N sum q_i v^i x^{d-i}=0；取 C=N+d，对 j>C 用该关系乘 v^C x^{j-C} 并归纳得 v^j|v^C x^j，即共同 c=MC。
- prop:bk-frob-all-powers-548：局部化 1-uR 使 u 进入 Jacobson 根基，取 M=h+1 与有限族共同 C。迭代 u^hD_j=sum c_ij D_i^ell，a_k=h(ell^k−1)/(ell−1)≤h ell^k；u^{(h+1)ell^k}|u^{C+a_k}D_j，取 ell^k≥C+m 消去，得 u^m|D_j。局部化整除清分母为 (1-ur)D_j=u^m a，模 u^m 的有限几何和逆传回原环。
- thm:bk-tensor-point-descent-548：B 平坦 A 代数，R=B⊗_A B，U=u·1 非零因子由平坦性；D_j=x_j⊗1−1⊗x_j。在 R[1/U] 的两份差方程清共同分母，完备完美估值点杀差，应用任意阶整除，再作用 z⊗w↦pr(z)w，pr(1)=1，得到 u^m|pr(x_j)−x_j，B 分离即下降。无需 R 分离。实际 k[[X]] 为 DVR，D 无挠故平坦；收缩与真实 residue TopBasis 识别仍须保留。
- lem:bk-witt-primitive-548：W(O) 关于 T=[x] 完备分离可逐 Teichmuller 系数证明；T|ell a 由模 ell 消去首坐标得 T|a。E'=T^e+ell w、w 单位给 T^n|E'a ⇒ T^n|a，故 T^n 不在 (E') 且 (E') 闭。商中 ell=−T^e w^{-1}，反复对 a=[a0]+ell a1 作估值整除二分，非零商类写为 [y] 乘单位、y|x^N。乘积非零，ell 不在 (E')，素性成立；不要求估值秩一。
- prop:bk-fixflat-two-embeddings-548：两倾斜映射在 k[[X]] 上一致，Witt 提升在 W(k)、X 一致，T 进截断给整个 S 一致；E'=[a]^e+ell w，w 单位。商整环中 ell 非零，经 theta 下降的两个整数环嵌入单射且在 O_K 一致，经典正规代数扩张共轭给 g∈G_K；代数数稠密给全部整数环模 ell 一致。f 的相容 untilt 根均代数，两映射相等及单射给 g 固定 f。对任意 y 的 Teich 元取首系数给 a^e|psi'(y)−psi(gy)，以 ell^n 次根替代再取幂，a 进分离得相等。
- 核投影回链：有限 Q_j 统一乘 f^m 进入 D，f 可逆的两复制同意 k((X))=OE/ell，原差方程乘 f^{m-m ell} 的系数；完备估值点由 FixFlat 与 Q 不变给点值相等。张量下降得 f^m Q_j∈k[[X]]，故 Q_j∈k((X))；非零列给残余核向量，与 Witt 饱和矛盾，Y' 可逆。在明确的标准 theta、BK 评价、倾斜坐标、OE 剩余域、收缩及实际 WSeed 输入下补足前轮两个 descent 调用。尚未验收全局公理依赖、Core.j_cris.bdd、实际 WSeed 供给及 AinfClosedMembershipLimit 的完整对象运输。
- prop:arith-fractional-lattice-708：非零分式理想 I，M=IN 为满格，取 a∈I 非零，则 aN⊂M；O_K Noether 给 N 有限生成，K 张成性由 M⊂span_K N。实际 NprimeDef 及非零 I_u 给 NuLat 满格，再由同一 eNu(u) 逆像给 Cons.nuOf；原秩正经满格及 eNu 得 a(w)>0。
- prop:arith-inv-frame-708：真实 H_v 正定时引用 Hermitian 谱定理取 X0=H_v^{-1/2}。实际正定由 BlockDat.HV_pos 及 ok1.ok2 的 conj/what2/irr 供给，不以可逆替代。
- prop:arith-period-cauchy-708：在有限加权直和用 Cauchy–Schwarz，若 ||Bx||²≤t||x||²，则 |sum w_c^{-1}<Bx_c,y_c>|²≤t(sum w_c^{-1}||x_c||²)(sum w_c^{-1}||y_c||²)。真实 Gram、共轭及 branching 范数仍须验收。
- RowsU 实际链：RowsUOfColPins→MemberRowsOfKernelDatumSizes→ColumnsMemberRowsOfLogLevelLe，先由 kernelHalf_chainNumbers_any_levelPrime(CY) 选 C≥0，C0=max(2(16+CT),6C+1+2C²,4C(CT+C))，选择先于 D,L,u。ExistsHtNumsOfKerSideLastSide 以九个 KerSide 与十一个 LastSide 字段组装 hn，hPn=A，C2/Cth/C4/c5/c6/C8/Ce=C，ev=Cev=0。实际 period_le 与 frames_tilde_gamma_values_alt 之范数传递需同一 X0、ip 非负、colPer 等式、colsIn_isometry、famFramed、interlace/sameShift。真实 KerTies/KerSizes、NumReads、T 对数界、HEq 运输保持，底层 KernelHalfChainNumbersAnyLevelPrime、LastMapHalfRecNumsOfLogLevelPrimeLe、KerChainMatricesWithNormBounds、frames_tilde_gamma_values_alt 未验收。没有将 RowsU 外层包装当作 hd 已供给。
- 五板块：I 仅逻辑归约；II/V 真实 RowsU 链推进，仍余上述实际半链、评价、hDIV/InEta、FoldOK、MainX、LinkDIVt；III/IV 残余域下降在明确输入下接合，WSeed 实际供给、统一分母、GeoOne、Row0b、VWin 未整体闭合；H 未无条件证明。第211章反例证明项隔离及独立 Lean 内核重放未完成。

### 固定上游实际读取（相对于仓库根目录）

| 路径 | blob |
|---|---|
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DescentOfPointsKilled.lean | 69e69579848933ed507ab921d6ea43a68509bb4e |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFixFlatOfTiltMapsAgree.lean | 5d7e9788517dfc79f85e5b9c8cb11246d53d0b06 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DvdAllPowOfFrobeniusEqKilledByPerfectPoints.lean | 28a033f9d02765fae6fa61cb384a7f615addf3bd |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/RingHomEqOfPerfectOfDvdSubAdicSeparated.lean | 3b3b7695d81a4b12ca5f6d66a7a76f4f4f66ad07 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsGaloisEqEmbeddingsOCModPrime.lean | 625581cefff9cb381dc42fb22839d6f8ddc05780 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/WittVectorMapBreuilKisinEvEq.lean | 4a56860d02191521c8de4f85ed5e31f081c19d72 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/PowDvdOfVanishingAtPerfectValuationPoints.lean | 0ea8debd935ea8f4f74d0702e2992d30c5247c8f |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/FrobeniusPowEquationDvdAllPow.lean | fe76a9ab0bde70b2fc028b30f30f2469e0b7ca38 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsInjectiveMapIntegersClToWittQuotient.lean | ef1de3cb16a3adc6f36768a3771e8e8a66f1892a |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UntiltOfTiltRootFlatAlgebraicAndGaloisFix.lean | 4071919b79c2e4679eec70834d18050232ba2d12 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BoundedPowersOrExistsValuationSubringDvd.lean | b1fd475507d5268d29a4d530950396f9b67fb1cf |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/AdicCompletionValuationRingCompleteValuationDoma.lean | 6a84f857b0d3d59f4e121fa1553c9f20bc34b016 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/AdicCompletionPrincipalPerfect.lean | a4f1ff2ed82621f99798bcd52e3413f06162ef0e |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsValuationSubringAlgClosedNotIsUnit.lean | a94866f812611f03909ed8a17960bbd4cc42df5b |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TeichmullerDistinguishedSpanIsPrimeAndNotMem.lean | b0fa9408c7a61be1e16c56a38b31dca51b9d401a |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BreuilKisinEisensteinImageTeichmullerPow.lean | ad2ba31784fcd59dd2c0f0e14a8a23e3ce497416 |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TeichmullerDistinguishedRegularSequence.lean | 62870e8b2d319bc28d16e0ccf69263bf8625c03f |
| src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/WittVectorTeichmullerIsAdicCompleteOfPerfect.lean | 1bf2e0f461311d59f1ecad0275cd628c4fa7f431 |
| src/Formalism/LocalToGlobal/PtKOfReal.lean | 71efb8f1676d938b1fe05429236f0fa65e91a2a3 |
| src/Formalism/LocalToGlobal/Wire4F.lean | b758ac9aa872b336c778f9a12c9924e0178217b4 |
| src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowsUOfColPins.lean | c1f4649a62514ee3f585165f3a1267cb3bde058d |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KernelColumnsFromTies.lean | f3d1808b6197e024d36234e7f4104395ce9eb929 |
| src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkedFamiliesFixedValues.lean | 65d4793a1085d6d7dd1970b747da816ded4e3d7d |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/MemberRowsOfKernelDatumSizesStatement.lean | 9220d1fc51cd55ea126d003c62d353af9e34b420 |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/MemberRowsOfKernelDatumSizes.lean | ed670c814e5be63694acbee70b883bb00fac231a |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ColumnsMemberRowsOfLogLevelLe.lean | db3eb3302d377cbf043347596117bbffe8bd45f1 |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/IsLatticeOfEqSpanFracSmul.lean | fa946e7e9a99ceb33e95bc9707ffcd97ddc9e160 |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsHtNumsOfKerSideLastSide.lean | fbe14950f209b506e83959ad46fb78d854459404 |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsInvFrameOfPosDef.lean | 96b1b789a2cff5a00312de10eb2e3e26ce024d2b |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/PeriodBoundLastLog.lean | f34230f0e4bdd936da303780cde45eedc8946119 |

30个不同上游文件全文或关键段读取（含一个 Statement）。本轮实际容器检查 xelatex、latexmk 位于 /usr/bin，lean 无路径，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com，退出128。既有 grh-closure-tex.yml blob f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e，contents:read、仅上传 artifacts；查询 9170332 的 PR 触发 workflow 列表为空，不能据此判断 push 编译。未取得最新 PDF/log、未提交编译产物，未改工作流或定时设置。下一轮优先实际 WSeed/统一分母、RowsU 两个半链、GeoOne 的全局供给与终端依赖，不重复本轮下降或基础格论。


## v0.193 — 典范晶体比较统一分母、核侧均值及 RowsU 矩阵范数（2026-11-25）

基于 v0.192。原第541–548章 [86766c2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/86766c2783c6d7390101332029fd8e7f8c7b8852)，blob d5f6d5483e2d96de058afd0656dc2c106282bd8c，新增4406字符、200个唯一标签、8编号章。原第701–708章 [d8aa4f45](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d8aa4f457e0b9638a484a64b7a710387c7a59149)，新增5251字符；三处同一算子记号订正 [a42e4cb](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a42e4cb9bdffceb7b361264913bafb108d44e30a)，最终 blob 52e7d3b8a641d664e8ccd700e82ed4181a99c9bf、174个唯一标签、8编号章。正文块9657字符（记号订正前），10项主要证明桥。新增环境配对及内部引用静态检查通过，不新增文件或编号章。

- prop:bk-xi-quot-complete-548：标准 Fontaine theta 满射、核(xi)，目标特征零整环给 xi|ell a ⇒ xi|a；消 xi 归纳至任意幂。若 a=xi^n b_k+ell^k c_k，饱和性与整环消去使 b_k Cauchy，故理想闭；商 Cauchy 代表逐级调整 xi^n 倍数，取 A 内极限。B_n=A/(xi^n) ell 进完备分离并注入 P/I^n。
- prop:bk-cris0-den-548：Acris0 的真实 span 为 xi^k/k! 的有限 A 线性组合；k≥n 的项属于 I^n，k<n 用 Legendre 赋值公式 v_ell(k!)≤k，ell^n 清分母。得到 B_n⊂R_n⊂ell^{-n}B_n，统一指数 n 而非逐 x 选择。
- lem:bk-cris-sandwich-548：B 完备分离、B⊂R、ell^N R⊂B 给 B∩ell^{k+N}R⊂ell^k B。分离由夹逼；Cauchy 序列 b_k=x_{k+N}−x_N 在 B 收敛，再加 x_N 给 R 极限。不宣称 ell 可逆环境环 ell 进分离。
- thm:bk-cris-canonical-j-548：各 R_n 完备，D→R_n 延拓至 Acris；稠密与分离给商映射相容，逆极限构造 j。eval_n(ell^n j(x)) 来自 A，故 N=n。任意两个 on0/bdd 映射取共同分母 M，x=s+ell^k z 给 ell^M eval_n 差在 ell^k B_n 对所有 k；分离后消单位 ell^M 得唯一。实际 Core 的 j 由唯一性识别为该构造，Galois 相容由共轭与唯一性；仍须保持真实 AdicMaps.exists_acris_completion、RingIface.exists_bdRp_equiv 和 theta/xi 识别。
- prop:bk-cris-fil-approx-548：若 x=s+ell^r z、eval_n j(s)=0 对所有 r，乘 ell^n 后进入 ell^r B_n，分离消去得 eval_n j(x)=0；s 可属于 Acris。接 JMemFilPOfApprox 和前文圆盘闭理想。bdd 的具体构造不再作为独立缺口；WSeed 的实际比较矩阵及 filtration/DR/Galois 字段未整体闭合。
- prop:arith-kernel-log-bounds-708：SizeRowsS 给 b≥2、fN_m≤b、v≤b/2、4x≤b、a=xb。8+32fN_iN_{i+1}v≤32b^3≤b^8；nuAbs≤3aN_i≤b^3，2nuAbs+2≤4b^3≤b^5。取对数得 8L、5L，保留实际 size 字段。
- prop:arith-kerside-mean-708：行权和为1、列平均为1/d，有限换序传递 logOm 均值及 theta 平均≤2Ct L；真实类数 h、指标数 n≤exp(EU) 给两半对数和≤2EU（源 log 0=0）。U=errUnit=fm²N_m² log(g0g1T)≥0。E=Cc+Ci+Cy，C=CK+2E+2max(Ct,0)+20+2max(CY,0) 先于 D,L,u；真实 place weights 与同一系数域 M、FactorBounds、kernelBound_wt 保留。CK 的实际矩阵步、Chowla–Selberg 公式的实际适用、类数与指标估计仍待验收。
- prop:arith-lastside-log-708：nBr_z=lam1−D0，logc=(Nn−1)D1 log(2a)，logxi=Nn(Nn−1)log(2a)/2；正交范数上界及同一 pl 换元给 lastLog≤−sum(lam1−D0)logT+sum(2logc+logxi)。真实 D0≤Sc+m eta+1_top bT、D1≤3D0+Sc+eta 来自 bottomRank_sum_le_two_mul_totalRank、dOne_le_place 及 hcloud/hoff/tops，未将其条件消掉。orthNormLogBound 仍须核验。
- prop:arith-cb-singleton-708：全复数域嵌入 K 在 C 稠密（Q+Q alpha，alpha 非实），实质矩阵步范数界连续延拓至复向量。取 AA,Cl 单元素，gamma=epsilon=hcl=1，Phi_i=X_i^-1，T_j=X_{j+1}^-1 sigma(K_j)X_j，tmax=exp(t)，cbSq=exp(t)，log cbSq=t；无额外维数损失。
- prop:arith-bilin-opnorm-708：真实双线性 g(y,F)=F^T S y，连续延拓后 M=X0^T S X，取 z=conj(Mw) 给 ||Mw||^4≤exp(A)||Mw||²||w||²，分零情形消去得 ||M||op²≤exp(A)。dualFrame 的逆是转置而非共轭转置。实际 KerChainMatricesWithNormBounds 用同一 ChainTie，t_jv=sum_{min(no(l),Q.n)=j} hn.sz(l,v)，普通步按等号、末步按≥；FactorBounds 和 period 实际输入仍保留。
- 实际周期评价：EvIpAtLeNormAtSq 由 mu=1 得 QE=空，columnEvaluationOk 同一 F' 与 ev(F) 的 zOfRow 像相等，单射识别，FramesTildeGammaValues 经 HEq 调 classSum_le_frameNorm_sq_good_part。未验收该最后的 class sum 界，不以 QE 空集替代范数。
- 五板块：I 逻辑归约；II/V 核侧均值及末端矩阵接口推进，真实矩阵步、class sum、FoldOK、MainX、hDIV/InEta、最终整除未闭；III/IV bdd 构造及唯一性推进，真实 WSeed、GeoOne、Row0b、VWin 未闭。H 未无条件证明。第211章反例隔离、独立 Lean 内核重放均未完成。

### 固定上游实际读取（相对于仓库根目录）

| 路径 | blob |
|---|---|
| src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/IsCrisP.lean | 3eb440312bf2334c07f8070eb545949b53aa0f75 |
| src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsCanonicalAcrisToBdRPlus.lean | 4c2ae489efab4fc5b3ef1165e7d9fa8859ca2ca3 |
| src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CanonicalAcrisToBdRPlusUniqueEquivariantApprox.lean | ade038a5d072a54bd0fb33e2c31167e7dacc053b |
| src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/FontaineXiPowSaturatedQuotientComplete.lean | d7b407239660e38826f60adf82752ed8f7dcd8aa |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KernelHalfChainNumbersAnyLevelPrime.lean | fb0cf81fac9165c468cf8e5542c7be24306f489a |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/LastMapHalfRecNumsOfLogLevelPrimeLe.lean | f2c6411f791cbdafec5ff473be09858744f7e6fe |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/KerChainMatricesWithNormBounds.lean | ae50a750d5ec96d4661220800206e450cc7014fa |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsCbData.lean | 9a25a318306aca516fa8f6800df4e2f014a0d0f2 |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/OpNormAtPairingSqLeOfValueBound.lean | 24e67365573523a102c742d881756d98edad515f |
| src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EvIpAtLeNormAtSq.lean | b7eb2cb941f8f0177c293432d1247d4151d5e1ed |
| src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FramesTildeGammaValues.lean | 2dd08271cc2b972c047456ffb542057acc04005a |

11个不同上游文件全文或关键段，另搜索定位下游调用。实际容器检测 xelatex、latexmk 存在，lean 无路径，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com，退出128；本轮未取得 PDF/log，未提交编译产物，未修改工作流或定时配置。下一轮优先 WSeed 实际比较、classSum、实际矩阵步及 GeoOne/终端依赖，不重复上述已写出代数。


## v0.194 — 晶体 Seed 实际矩阵、Lefschetz 接口与类和等距（2026-11-25）

基于 v0.193。第541–548章 [954b96b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/954b96b1288de224084184a52d2673a2a0aa7a3d)，blob 1c9cab850ac929707ac5afe5215db996000ec7d8，新增5336字符、205个唯一标签、8编号章。第701–708章 [6266d2f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6266d2f06f86b95621033557e063931b063433c6)，blob 7aa86ad00a42d4a95fa1a76eee82b671442b3a00，新增3993字符、179个唯一标签、8编号章。合计9329字符、8项主要数学桥，新增环境配对与内部引用静态检查通过。新增文件/编号章为0。

- prop:bk-invariant-matrix-548：对真实晶体表示直接引用 Fontaine 比较同构 Dcris(V)⊗K0 Bcris≃V⊗Qell Bcris，以稳定满格基取坐标得 U、U'=U^{-1}；rho(g)g(U)=U。A0=U'phi(U)，A0^{-1}=phi(U')U；phi 与 Galois 交换且 rho 固定，二者不变；经典 Bcris^{G_K}=K0 给系数域，取共同分母 F=ell^{c1}A0、F'=ell^{c'}A0^{-1}，c3=c1+c'。源从不变列张成和 RatioInvariantInK0 构造基，中文直接引用标准比较而不重复。真实 LocTied/Fits 同构与作用识别仍须保持，晶体假设不可省。
- prop:bk-log-disc-unit-548：m=i_A([eps]−1)∈theta 核，临界圆盘范数≤ell^{-1}；ell=2 时 delta=eps^{1/2} 的 untilt 为−1，[delta]+1 与其减2 的范数均≤1/2，乘积给 ||m||≤1/4。故 ||m||≤1/3，||m^k/(k+1)||≤(2/3)^k；v=1+sum(-m)^k/(k+1) 为单位。Core.t_log 的 ell 进逼近经有界 gamma 识别极限 gamma(t)=mv。真实 IsPer 及本原相容圆分系 Teichmuller 差相伴性给 gamma(t)=mu e a，e=i_S(E)、a=i_A(tau)。相伴性来自实际相互整除，不从范数相等推出。
- prop:bk-seed-matrix-assembly-548：实际 GX=e^{2N}w、X'G'=e^{2N}w' 由 filtration 下降；XX'=ell^{c2}e^{2N}I、GG'=(mu ea)^{2N}I，消去 e 得 wX'=ell^{c2}G、ww'=ell^{c2}mu^{2N}a^{2N}I。W=mu^{-N}w、W'=ell^{-c2}mu^{-N}w'，WW'=a^{2N}I、V=WX'=ell^{c2}mu^{-N}G。将原 Frobenius/Galois 方程代入，利用 Phi(a)=ea，得 ell^{c1}Phi(V)=Phi(e)^N VF、(ea)^N rho(g)g(V)=g(ea)^NV。原 gamma 与圆盘作用相容、实际 fits/Hodge/noPole/IsPer/filtration 同一对象仍需核验。实际 exists_frame_sst 的晶体支为 crys_seed→exists_trivial_cocycle_crystalline_period_data，非晶体支为 exists_semistable_lattice_periods_acris→semistableSeed_of_acris_periods；本轮不把晶体支接合当作后一支 WSeed 已存在。
- prop:geo-lefschetz-clopen-548：明确 smooth projective、有限 etale、有限重合点 F、实际切矩阵及 det(I−A_y)≠0，直接引用经典全纯 Lefschetz 重合点公式；外幂迹为 det(I+TA) 系数。有限开闭 Z_j、Y_jk 分块，迹仅取对角块，重合点唯一归属 Y_jj，局部矩阵不变。源 integral 版本另调用 chart-lift/Cech 微分比较。本轮只覆盖 weight_one_geometric_realization 所需公式的经典接口，不宣称真实模空间、非退化性、HodgeEig/GroupTop 目标谱或 GeoOne 已供给。
- prop:arith-orbit-mass-708：H⊂G 有限指数、稳定子有限、轨道商有限。固定 Gx，H 轨道对应 H\G/G_x；G_x 在 H\G 上右作用，轨道大小 |G_x|/|H_gx|，求和为指数，乘 G 不变函数并除 |G_x|，得主层类和为 level 类和乘指数（方向明确）。
- prop:arith-level-index-708：真实第一对角块 beta 的核为 principal 层，指定素位 diag(p_v,I) 给任意 p∈P.grp 原像，其他素位及另一积因子取单位；第一同构定理得 [G:H]=|P.grp|。实际 rowSG、HPar、rowTyKK 识别为必要输入。实际 F'∈level EqFun 且 pairAt_rho/row_act_rat 保度量，故轨道权函数 G 不变。
- prop:arith-classsum-frame-eq-708：真实 E_L P_L v_E=v_E，HV^sigma=c^{-1}(v_E^sigma)^*H^sigma v_E^sigma，(X0^{-1})^*X0^{-1}=HV^sigma。restriction 坐标化为 v_E F，principal Gram=x^*H^sigma x，除 c 后恰等于 ||X0^{-1}sigma(F)||²。源实际得等式后取 le。good_part_hermitian_spec 的 cmMax 保证共轭转置通过嵌入，BlockDat.lf_lvl_vE 与 CSD 有理基/Gram 公式必须为真实输入；接 EvIpAtLeNormAtSq 的 zOfRow 识别，不声称任意星运算与嵌入相容。
- prop:arith-matrix-step-absorb-708：U≥0、CK=C1+Cc+Ci+Cy；实际 liftBound L_j≥kb_j+2(Cc+Ci+Cy)U。普通步指数损失 2Ci+2Cc≤2(Cc+Ci+Cy)，末耦合 Ci+4Cc+2Cy≤4(Cc+Ci+Cy)，两项余量吸收；非负平方范数保持方向。实际 C1、Cd、类数、指标、YbSet、有限数据与 ChainKernelBound、coefficientGram 仍待验收。不能从数值吸收推出真实 kernel 估计。
- 五板块：I 仅逻辑归约；II/V 类和等距及实际矩阵步常数接合，剩余真实有限数据、kernel、FoldOK、MainX、hDIV/InEta、最终整除；III/IV 晶体 Seed 归一及 GeoOne 经典公式接口推进，非晶体半稳定 WSeed、真实比较/几何供给、Row0b、VWin 仍未闭。H 未无条件证明。第211章反例证明项隔离与独立 Lean 内核重放未完成。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsCrystallineLatticePeriodsOnDisc.lean | 296c6fafe28cfb4c42cec78414fc497e358ba528 |
| AbelianVarietyTheory/Proofs/DivisorProofs/ClassSumLeFrameNormSqGoodPart.lean | 88bc4225811fcd9c983e64c457099c370c919775 |
| AbelianVarietyTheory/Proofs/SatakeParameters/LefschetzFixedPointFiniteEtaleCorrespondence.lean | aac9adb87289e23b0695ccf0307535f9a9f91713 |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/LefschetzFixedPointFiniteEtaleCorrespondence.lean | e8dda5d174faa367dd7e786b98a5a68308efc83d |
| AbelianVarietyTheory/Proofs/DivisorProofs/GoodPartLevelFormInfinitePlaceEqClassSum.lean | 0f92ad5619080ea6eb598d9df640f53b28ab2a29 |
| AbelianVarietyTheory/Proofs/DivisorProofs/LevelIdempotentMulLevelProjMulGoodPartEq.lean | c7949f88b75894c910272325d68ae5a80f568c95 |
| AbelianVarietyTheory/Proofs/DivisorProofs/ClassSumMetricEqGramAtInfinitePlace.lean | a40d755723b55fea5312b16587067dbfe2cec653 |
| AbelianVarietyTheory/Proofs/DivisorProofs/ClassSumPrincipalLevelEqCardMulClassSum.lean | 7b23d603dac0b395ab28f23431a0bc754ad2d0e1 |
| AbelianVarietyTheory/Proofs/DivisorProofs/OrbitMassFormulaFiniteIndexSubgroup.lean | 66146947368fb386e6485be2b69ba7fd5cd05768 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CrystallineLatticeDiscPeriodDataOfAcrisPeriods.lean | 1dcb4721c0e93143c3a4f8eba5aed2bdc0b0a4fe |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsInvertibleInvariantPeriodMatrixBcris.lean | f5e647bd8deedafc26624d6ef8a7218ded3c2afa |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/CrystallineLatticeBasisSpanInvariants.lean | 0dc5b5d6f67498923565471ae8715fbf3faf467c |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleCorrespondence.lean | 5e48d68bd19325dec671134153387ad2e5a2f274 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/RatioInvariantInK0.lean | 6c04b2dd9888ff35c58f41cbc92b9346f4b2b963 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/DcrisSpanTensorBcrisRat.lean | a1a3fa423e6a961f037d1bfa83a5e3a9b6ef9207 |
| AutomorphicArithmetic/Foundations/EtaleClopenDescent/HolomorphicLefschetzFiniteEtaleIntegral.lean | 9667312963099c67e466867e2db55d65d9bd853c |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/AcrisLogTeichmullerAssociatedSubOneOnDisc.lean | 86856b9aaded18aeaf2e6585476b6e39b3e1e2d6 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/TeichmullerTiltMinusOneAssociated.lean | 51946e0d14ce6be69bbd237e1ccdce69a051216b |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFrobeniusMatrixCrystallineModuleOverWitt.lean | dcbeb8671465d79ea2b7e1e8b614e5b011b564a0 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/PeriodRingCoreCrystallineDeRhamInvariants.lean | ad807882d99e97567e355db64f2bb0ce94cf6552 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/NormTeichmullerTiltMinusOneLe.lean | 74a3bb75d08d763cd4ffa94d936355e6d0e4fce9 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/MemMaxUnramifiedOfCrystallineRatio.lean | ef7b41e3a10d352623c7dc82775a5a705df5588c |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsBreuilKisinFrameSemistableBoundedJumps.lean | 2c3fae97c61580219efbce22d3a2b3e56288732c |
| AbelianVarietyTheory/Proofs/DivisorProofs/RowLevelPrincipalFirstBlockIndexEqCard.lean | f5d74cae96000fa39d592a85ccf713bf5aba7ef6 |
| AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/NormsMatrixStepsCoupledFactorBoundedAnyLevelPrim.lean | f1885729a301c5a9ff0d9583bdbeb158ab4cce2a |

25个不同上游源文件全文或关键段。实际运行容器检测：/usr/bin/xelatex、/usr/bin/latexmk 存在，lean 无路径，/mnt/data 空；git ls-remote DNS Could not resolve host: github.com，退出128。回读现有 grh-closure-tex.yml blob f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e，push 路径匹配、contents:read、仅上传 artifacts。查询 6266d2f 的 PR workflow 列表为空，不代表 push 编译结果；没有取得 PDF/log 或推送编译产物。未改工作流或定时配置。下一轮集中在非晶体 WSeed 实际供给、真实 ChainKernelBound/有限数据、GeoOne 目标谱与终端内核依赖；不重复已重构的统一分母、残余下降及类和代数。


## v0.195 — 非晶体半稳定 Seed 扭曲接合及真实 ChainKernel 平方界（2026-11-25）

基于 v0.194。原第541–548章 [446928a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/446928aea99dfffab7396b3053cb55a9bd70c6c9)，blob b7c6238342a76d7e1ac37078aedd7cbeabe0b47a，新增5660字符，211个唯一标签、8编号章。原第701–708章 [233da6e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/233da6e62a2f53a0f46468ad50f522feeed81449)，blob 17d33a3456789c875128377a2d7dff7cf0da9d2e，新增2983字符，183个唯一标签、8编号章。合计8643字符、8项主要证明桥。新增环境配对、内部引用静态检查通过。不新增文件或编号章。

- prop:bk-sst-exp-den-548：M^d=0，k0=v_ell(d!)+kd；对 i<d，v_ell(ell^{k0}/(i!ell^{ki}))≥0。有限指数乘积由二项式系数恒等式给 E_M(x)E_M(y)=E_M(x+y)，逆为 E_M(−x)。实际 kap 在 Acris 整系数定义，进入 Bcris 为 ell^{k0}E_M(ell^{-k}c(g)t)，FixFlat 上 c(g)=0，kap=ell^{k0}I。非晶体支不能置单值算子为零。
- prop:bk-sst-exp-approx-548：若真实 lambda 满足 g(lambda)=lambda+c(g)t，f(s)−ell^{k'}lambda∈Fil^m、s∈ES，取 q=v_ell(d!)+(k+k')d，L_±=ell^q E_M(±ell^{−(k+k')}s)∈M_d(S)，乘积 ell^{2q}I，L_-≡ell^q I mod E。商滤过中有限指数参数相消得 kap*g(f(L_-))−ell^{k0}f(L_-)∈Fil^m。实际 U 的扭曲 Galois 方程使 U E_M(−ell^{−k}lambda) 为不变矩阵；源 M=−ell^k 乘原单值算子，符号与 c(g) 保持同一。真实 s 的供给独立保留。
- prop:bk-sst-log-reduce-548：实际 y∈BdR 的差为 c(g)t∈Fil^1，若 FilInv.const_of_invariant_mod 给 c0∈K，使 lambda=y−c0∈Fil^1，则 lambda 差不变；对真实 s 的差分逼近，x=f(s)−ell^{k'}lambda∈Fil^1 且 g(x)−x∈Fil^m。再用同一下降给 c'∈K∩Fil^1=0，得到所需逼近。m≤1 直接成立。实际 ExistsLogTeichmullerPowSemistablePeriods 取 c(g)=deg(E_p)c_pi(g)；逐阶对数差逼近和 FilInv 的实际证明体尚未验收，不以 BdR^G=K 代替商不变类下降。
- prop:bk-sst-fil-nopole-548：在 BdR+ 中 ZZ'=t^{2N}I，反向乘积由分式域消去。真实 Galois 方程左乘 X'Z'、右乘 g(X)，得 t^N ell^{k0}X'Z'rho(g)g(ZX)=g(t)^Nt^{2N}X'kap_g g(X)。两个过滤输入给左侧 t^{5N} 整除，右侧标量 t^{3N} 乘单位，消去得 X'kap_g g(X)∈t^{2N}。引用标准 BdR+ DVR、j 等变；圆盘过滤下降给 e^{2N} 整除，上一指数逼近给 e^m 扭曲余边条件。
- prop:bk-sst-seed-assembly-548：同 v0.194 G=ell^{-c2}mu^N V，真实扭曲方程 (mu ea)^N ell^{k0}rho(g)g(G)=g(mu ea)^N G gamma(kap_g)，消共同单位得到 (ea)^N rho(g)g(V)=g(ea)^N V tildeKap_g，tildeKap_g=ell^{-k0}gamma(kap_g)。FixFlat 上为 I。乘积/Frobenius 复用前轮，未重复；实际九字段的扭曲整除与余边接合写出，仍保留 SemistablePeriodsOverAcris、ExistsTwistedModificationAtE 的真实 Z,Z',X,X' 过滤及清分母供给。
- GeoOne 精确分叉：geometric_realization_of_weight_one 调 geoOne_of_parts steps_holds (kodaira_spencer_of_weight_one hW) Pl.planEx_holds。Steps=crysStep、jumpStep、phiStep；JumpStep 由 htSpecGood、crysStep、repEx；KSAll 六项 stdEx、kSEx、kSNice、ksGood、ksCong、ksHodge_of_geo(hW,FixK)。经典 Lefschetz 仅覆盖 hW，不覆盖剩余比较、几何供给。
- prop:arith-jet-square-708：J=G^{CA}(TG)^{4g}sqrt(3(2gr+1)^g)exp(L/2)，G,T≥1,r≥0,1≤g≤A；平方并用 G^{2CA}≤(GT)^{2CA}、(GT)^{8g}≤(GT)^{8A}、3≤8^g，得 J²≤exp(L+g log(8+16gr)+2(C+4)A log(GT))。真实 G=g0g1,T=Pr.T,r=rd,L=logTh,g=fNiNi+1,A=fm²Nm²；统一 CK=C+4 先于具体字与参数。
- prop:arith-jet-weight-factor-708：非负整数权重 s=sum nu，P=sum ph(nu)，(exp L)^{−s}exp(1)(2s+2)^{2ab}exp P=exp(P−sL+1+2ab log(2s+2))；实际 WeightsRows 逐坐标识别 W.nuW=N.nu、非负 toNat、pl 换元，乘积变指数和，接 kernelBound_sq 的真实定义。不能以总和相等代替逐坐标 ph。
- prop:arith-chain-local-scales-708：实际 rowSG 的范数乘积 G^f，cA=G^{fA}，cB=T G^{fB}=(TG)G^{fB−1}，f,B>0；G,T 奇数给 cA cB 奇。muInvDet 像模零或一给比的模≤1（总化零逆），实际源在平凡 tuple 分支给模一。BadPrimesSharp 的未共轭、2 可逆、g_i∈P\P²、其他素数不入 P 等真实字段不能只从奇数性推得。
- ChainKernel 实际链：host 参数运输→FamilyVectors/FamilyTie 的 baseVector→PeriodLattices/CosetRefinement/periodLatticeIdeal_trivial_at_badPrimes 给 hInd→同一 FieldOfDefinition hJ、MeanPeriod 非零 cD→PaddedLastEntry.block(真实 SmallDatum、IsSdLat、标架与 hsc)→tmax→显式数值界。数值吸收已重构，不宣称实际 block 或真实 kernel 估计已无条件证明。
- 五板块：I 逻辑归约；II/V 数值和真实尺度接合推进，实际 block、SmallDatum、FamilyTie、PeriodLattices、CosetRefinement、FoldOK、MainX、hDIV/InEta 与终端整除未闭；III/IV 非晶体扭曲 Seed 代数接合推进，真实对数逼近、FilInv、比较对象、GeoOne、Row0b、VWin 未闭。H 未获无条件证明。未运行 Lean 内核，第211章反例 proof-term 隔离仍未验收。

### 固定上游实际读取（相对于 src/Development）

| 路径 | blob |
|---|---|
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsSemistableLatticePeriodsAcris.lean | 005ce3c9815eeba6db53f858c64a0434595f9874 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableSeedOfAcrisPeriods.lean | 66e76fc194a2969d964bc91fd3c7844e1590b060 |
| AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ChainKernelBoundAtEmbeddingAnyLevelPrime.lean | 2b2bd7a5380f854ffc8ff08041c87780bac4e801 |
| AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases/GeometricRealizationOfWeightOne.lean | a3966183e2d20f54fc7109a14dcf14979d89d8e1 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodMatrixAtLogZero.lean | 702c557cdc9409a3181f156ae8f28c4bde660d1a |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableExpCocycleCoboundaryModFil.lean | c752b0492209cfff3ca4d4b29e7db69e441d1279 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/EcoefQNormLe.lean | c803cfeeb012597ede13e8c63ff6ce669491a274 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistablePeriodsOverAcris.lean | a9a4b167377ac18bc7fdff175351f6a07fcce9ff |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/SemistableInvariantBdRPlusBasisApprox.lean | 3e7fe252e04747cbc2d7e2973a8e0368e3715209 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsTwistedModificationAtE.lean | 016f7a347cd752f47039447dce9745ed0f6ca7e0 |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsLogUniformizerTiltBdRPlusCocycle.lean | 0be499686ccd9bac9241b2e450365e9018e7d1ce |
| AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsLogTeichmullerPowSemistablePeriods.lean | 0fe4582beabc5311476a640f9d259d12b898b381 |
| AbelianVarietyTheory/Proofs/DivisorProofs/JetBlockBoundLeExpKernelBound.lean | 74429a5fc5701543c45a4015a3033e6de107b6e8 |
| AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/NormMuInvDetZeroOrOne.lean | 8ead8b76bce299872ba476fa71215ca3b82745f7 |
| AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/BadPrimesSharp.lean | a7c52ff07d236d0e4ad3480752efa93e70703d25 |
| AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeightsRows.lean | 03579fd7bc321f114efc3b931330d0ea0e2a6a37 |

16 个不同上游文件全文或关键段。实际容器检测 xelatex、latexmk 位于 /usr/bin，lean 无路径，/mnt/data 无工程；git ls-remote DNS Could not resolve host: github.com，退出128。回读现有 grh-closure-tex.yml blob f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e（只上传 PDF/log 等 artifacts）；查询 233da6e 的 PR workflow runs 及 combined statuses 均为空，不能推断 push 编译成功或失败。未取得最新 PDF/log，未推送编译产物，工作流、定时配置未修改。后续集中 FilInv 与真实逐阶对数逼近、真实 block/SmallDatum、GeoOne 的明确分叉及终端 proof-term，不重复本轮代数。


## v0.196 — 有限滤过不变类、半稳定零点评价与真实 SmallDatum 拼接（2026-11-25）

基于 v0.195。仅修改原第541–548章与第701–708章及现有台账；新增文件、编号章均为0。正文提交 [28b11944](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/28b1194410a9df30eb4327fb4275acdc155455ed)（blob 8f912aa307129f787a336394ee2f965b5302dd99，新增4480字符、215唯一标签、8编号章）及 [148c0ae7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/148c0ae7d47f75159af38287314ce872bf5d11b4)（blob 877fa9cb3dc53f5f5333e3d91939a62d4e15d728，新增4152字符、187唯一标签、8编号章）。新增8632字符、6项主要数学命题；新增段内环境栈、引用及各文件标签唯一性检查通过，主入口208个 input 不变。章节内增加必要的证明小节而非编号章。

### 六项必要桥梁与真实剩余前件

- prop:bk-filinv-quotient-548：有限扩张 K/Q_l，标准 F^j/F^{j+1}=C_l(j)，直接引用 Ax–Sen–Tate 与 Tate 非零 twist 不变量消失（Tate 1967；Brinon–Conrad p-adic Hodge Theory §14）。x∈F^a 且 g(x)−x∈F^b，对整数 j=a,...,b−1 有限归纳；非零 j 的不变分次为0，j=0 从 K 减常数，得到 c∈K∩F^a，x−c∈F^b。a≥1 时 c=0；b≤a 时平凡。由此替代 v0.195 中 FilInv.const_of_invariant_mod 的额外未知条件，但必须保持真实 LocTied/Fits 的 theta、t、滤过及等变系数嵌入识别；不是由 B_dR^G=K 推出商不变量。直接回链 exists_lam 的两次使用。
- prop:bk-sst-trunc-log-548：固定 m，真实 q−l^M X∈ES、qr−l^N∈E^mS；在局部化 Ainf 的有限商 R 中 I^m=0、l 可逆。q 的两个评价相等，因 qr=l^N 得 r 的评价也相等；w0=(l^M X−q)r∈ES，a=f(w0)/l^N，b=f_g(w0)/l^N，则 1+b=(1+a)tau_g。有限截断 log 乘法恒等式给差 log tau_g；s'=sum_{h=1}^m (−1)^{h−1}(m!/h)w0^h l^{N(m−h)}，d_m=l^m/m!∈Z_l，s=deg(E_p)d_m s'，统一指数 m+Nm。实际 tau_g 的 log=c_pi(g)t 时恢复源 c=deg(E_p)c_pi，接 FilInv 即逐阶 lambda 逼近。剩余真实 q,r 供给、q 等变到指定精度、Kummer 对数识别，不把有限商构造当作这些存在性证明。
- prop:bk-sst-logzero-matrix-548：标准半稳定比较给 Q∈GL_d(B_st)，B_st=B_cris[L]，rho(g)g(Q)=Q；直接引用 B_st^{G_K}=K0。Y=Q^{-1}∂_LQ、F0=Q^{-1}phi(Q)及 F0^{-1} 不变，因而在 K0；∂_L^j Q=QY^j，足够高导数为0，Cayley–Hamilton 给 Y^d=0。U=Q|_{L=−b} 可逆；g(L+b)=L+b+c(g)t 和 phi(L+b)=l(L+b) 给两种评价相容，有限 Taylor 得 rho(g)g(U)=U exp(−c(g)tY)、phi(U)=UF0。实际 F,F',Mn 分别清分母，Mn=−l^kY 符号保留，FF'=l^{c1+c'}I。标准比较与实际 Fits 对象识别、Kummer 对数供给及 Hodge 格过滤修改未一并闭合。
- prop:arith-fr-local-prod-708：真实装饰指示 phiT 与局部标架坐标 A_P=(f'_P)^−1 x f_P；非零乘积给所有 S_T∪S_B 支持；c∈P 保证模 P 装饰不变（用 −z 反向），q_P|c 保证各 LocSmall 周期；嵌入绝对值乘积≤prod beta_P。空乘积及两集合重叠均可。真实 d'.Ok 模素位线性及 liftFr 双向格识别不可替换为任意装饰或同维格。
- prop:arith-locsmall-xiat-708：源 actual ordinary i+2<m，a=N_i+c_i,b=N_{i+1}+c_{i+1}≤M=N_m，c_i+1≤m。unfolded local function 的真实大小 q^{c_i ba} 与 inverse-volume q^{b²} 相乘，指数≤(c_i+1)M²≤mM²≤2m²M²；支持与周期保持。C=2；movedDatum、unfolding、relIndex、真实稳定子与特征根条件仍为明确的局部必要输入。
- prop:arith-matrix-entry-sharp-prod-708：取 S_T=Pr.vT(u)、S_B=rowSG、S=Sall，c=Pr.T(u)Pr.g(0)Pr.g(1)，真实 BadPrimesSharp 给 c∈P 和 q_P|c，实际 frsF/liftFr_lifts 给标架识别。prod q_P=(Pr.g(0)Pr.g(1))^f，Pr.g(j)=N.g(j)，故统一普通矩阵项大小为 (N.g(0)N.g(1))^{2fm²N_m²}。源 smallDatum_xiEntry_sharp 的 C=2 先于 CY,D,N,X,u 与全部标架。局部前件未闭合；不覆盖 firstCoupledKernel、lastKernel，也不从 SmallDatum 推出 PaddedLastEntry.block 的真实范数。

### 固定上游实际读取（路径相对 src/Development/AbelianVarietyTheory/Proofs）

| 文件 | blob |
|---|---|
| InertiaEigenvalues/ConstOfInvariantMod.lean | 4e3546fc587c43d88ea4b57a8c6da025a28ade63 |
| InertiaEigenvalues/DeRhamComparisonIsFiltered.lean | 6ddf120307579e0b56c897122b871e0f0347b7cf |
| InertiaEigenvalues/ExistsTruncLogGalModFil.lean | 7f3d2cdd88677dd959723279bd3ca207d9c56662 |
| InertiaEigenvalues/ExistsLogUniformizerTiltBdRPlusCocycle.lean | 0be499686ccd9bac9241b2e450365e9018e7d1ce |
| InertiaEigenvalues/ExistsLogTeichmullerPowSemistablePeriods.lean | 0fe4582beabc5311476a640f9d259d12b898b381 |
| InertiaEigenvalues/SemistablePeriodMatrixAtLogZero.lean | 702c557cdc9409a3181f156ae8f28c4bde660d1a |
| InertiaEigenvalues/ExistsSemistableLatticePeriodsAcris.lean | 005ce3c9815eeba6db53f858c64a0434595f9874 |
| InertiaEigenvalues/ExistsTwistedModificationAtE.lean | 016f7a347cd752f47039447dce9745ed0f6ca7e0 |
| InertiaEigenvalues/ExistsEquivariantLogSemistableToDeRham.lean | 3c45b870416fe822837e4a861520fc91b968512e |
| DecoratedLatticeProofs/ChainKernelBoundAtEmbeddingAnyLevelPrime.lean | 2b2bd7a5380f854ffc8ff08041c87780bac4e801 |
| DecoratedLatticeProofs/MatrixEntryFiniteDatumBoundedLevelSize.lean | b46662e3fcd66436007274e54003dfda5c852200 |
| DecoratedLatticeProofs/NormMuInvDetZeroOrOne.lean | 8ead8b76bce299872ba476fa71215ca3b82745f7 |
| DecoratedLatticeProofs/BadPrimesSharp.lean | a7c52ff07d236d0e4ad3480752efa93e70703d25 |
| DecoratedLatticeProofs/WeightsRows.lean | 03579fd7bc321f114efc3b931330d0ea0e2a6a37 |
| DecoratedLatticeProofs/UnfoldedEntryTypePrimeSupportPeriodSizeStatement.lean | 5de73305be9544fbafe4edacca27a4ca28d17898 |
| DecoratedLatticeProofs/UnfoldedEntryTypePrimeSupportPeriodSize.lean | e808f9717d6cdbc014e4b13fb9096df0467aa151 |
| DivisorProofs/CharacterSumLocalConstantSixth.lean | 94bebeafd5caabb5e10327f4a11b1df4554e6410 |

17个不同上游文件全文或关键段；固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。五板块状态：I 逻辑归约既有；II/V 普通矩阵有限数据已完成条件式拼接，局部 hom、耦合/末核、真实 block、FoldOK、MainX、hDIV/InEta 及最终整除仍开放；III/IV 标准 FilInv 与半稳定矩阵接合推进，真实 q,r/Kummer、Hodge 格修改、WSeed、GeoOne、Row0b、VWin 仍开放。H 未无条件闭合；独立 Lean 内核重放及第211章反例的证明项传递隔离尚未验收。不新增旁支文件或编号章。

构建实测：容器有 xelatex/latexmk，无 Lean 命令及完整本地工程，git ls-remote 因 DNS 无法解析 github.com 失败。提交 148c0ae7 的 Actions 两个真实运行 [45557181007](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/45557181007)（tex main、closure-main 均 failure）和 [45557180955](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/45557180955)（build failure）均已完成；三个 job 日志下载返回404 BlobNotFound，未确定失败根因。未取得新 PDF/log、未上传编译产物，不把静态检查视作编译。未修改工作流和定时配置。下一轮只回链 q/r 与 Kummer 对数、twisted modification 实际格、movedDatum 与 unfolding、耦合/末核、GeoOne 及终端依赖。


### v0.196 补充接合与并行提交去重（2026-11-25）

远程回读发现本轮期间已有另一笔 v0.196 正文及台账提交，故保留其原命题、编号及记录，不覆盖；本次实际正文提交为 [976f452](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/976f4529ca635cdacf044721a6459ec22f25c256)（5229字符）与 [ffa3cfe](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ffa3cfe6a276f6a2bf6a257d384e8fa1a5223032)（3216字符），随后去重提交 [8309373](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/830937364681cc02f02a8189197568019fcf01e1)（净减1330字符）与 [1ee29aa](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1ee29aacdf2521fcd621a4755d443c460044f084)（净减1806字符）。本次净增5309字符、4项新数学命题；最终两正文 blob 分别为 1e41214125e54b45e1c94cc82f599ea93407e535、6df9a5538a6aa935a2140432c87429c7a4feb816，219、189个唯一标签，各8编号章。已移除本次重复的 FilInv、普通 SmallDatum 两个命题，并改为直接引用上述已存证明；有限截断对数的重复证明亦改为引用。保留并行提交的 logzero-matrix 及全部原命题。未新增文件、编号章。

- prop:bk-eisenstein-lift-mod-548：S0=S[1/ell]，S0/(E)=K；特征零可分性给 E'(pi) 非零，在 S0/(E^m) 用经典幂零理想上的简单根 Hensel 提升 y，E(y)=0、y=X mod E。代表及两项整除清共同分母得 q=ell^M y∈S、q=ell^M X mod E、E^m|E_scaled(q)。在 BdR+/Fil^m，q 的两个 Galois 评价除 ell^M 为 E 的根且剩余 pi 相同，唯一提升给 q 的评价不变。保持标准 S/(E) 与评价。
- prop:bk-eisenstein-inv-mod-548：E=XP+ell w、w 单位，q=ell^M X+Ev；r0=−w^{-1}P、a=ell^{M+1}、b=−Ew^{-1}(ell^M+vP)，qr0=a+b。有限几何和给 qr=a^m−(−b)^m，故 qr=ell^((M+1)m) mod E^m，N=(M+1)m 独立于 g。
- thm:bk-trunclog-supply-548：真实相容根系给 g(f0)=f0 eps^{c_pi(g)}，Teichmuller 评价 tau_g 满足 tau_g−1∈Fil^1、标准 Fontaine 对数 log tau_g=c_pi(g)t。前两命题给既有 prop:bk-sst-trunc-log-548 的全部 q/r 同余与等变前件，应用其已有有限对数构造，k=m+Nm。结合既有 prop:bk-filinv-quotient-548 与 LogReduce，逐阶 lambda 逼近不再需独立 q/r 存在假设；仍以标准 Fontaine 周期环、真实 BK 评价及 Kummer 根系识别为前提。真实 b_x 的 Acris 对数存在、倾斜单位分解、Hodge 修改与比较对象运输仍待验收。
- prop:arith-jet-growth-transport-708：真实有限余类 |R|≤c^D、|F'|²≤(|R| beta c^D)² A H exp Q、H≤exp L，非负取平方根给 |F'|≤beta c^{2D}sqrt A exp(L/2)exp(Q/2)。源 D=[E:Q]ab，A=supConst，H=theta normSq，Q=unitSq。WeightSequenceGuards 仅给 PaddedWittNormSquare.BlockBound 与 PaddedLastEntry.BlockBound 的等价，不能由等价推出任一端。真实整函数增长、余类界、系数识别与 BlockBound 仍待验收。
- 本次核读固定上游16个文件（部分已在并行台账中记载），新增回链源及 blob：InertiaEigenvalues/ExistsApproxRootEisensteinAwayPrime.lean a6d846cf0298c0624ee655a8274d3d42fb07c886；EisensteinApproxRootGaloisSubMemBdRFil.lean 499f8a034c7d4ee4125e2df8706e03bd25bca7fc；ExistsMulSubPrimePowDvdEPow.lean 8da3573dc753c7267118f221f245cd9d401a7901；GaloisFactorTiltLogBdRPlus.lean 14184b0801de8f3d22d9b3da1378c3c5c897e854；ExistsTeichmullerLogUnitBcris.lean 8e5ef8f2b98633c69102afaacc14df8b892a042e；DivisorProofs/JetCConstMul.lean f45b6aa3bc1a47a17e23c0f555d2a7b7c714d888；WeightSequenceGuards.lean 67ab93105e886557d700d99ee407c8e36bf72753；CharacterSumLocalConstantFifth.lean bbfc5c47d03675495eaaff92f4fc5f346228117f；DecoratedLatticeProofs/MovedDatumSmallTypePrimeAnyLevel.lean 2d3a207cfa814ac46c916280363f6880557ee9eb。另核读 ConstOfInvariantMod、DeRhamComparisonIsFiltered、ExistsTruncLogGalModFil、ExistsLogTeichmullerPowSemistablePeriods、CharacterSumLocalConstantSixth、MatrixEntryFiniteDatumBoundedLevelSize、UnfoldedEntryTypePrimeSupportPeriodSize，哈希见上方 v0.196。
- 实际容器重测：XeLaTeX、latexmk 可用，Lean 无路径，本地无完整工程；git ls-remote DNS 无法解析 github.com，退出128。本次正文 ffa3cfe 的 PR workflow runs 与 combined statuses 均为空，不能推断 push 编译成功或失败；保留上方并行提交失败记录，未获取本次新 PDF/log，未提交编译产物。未改工作流或定时配置。I 仍仅逻辑归约；II/V 真正 BlockBound、局部 hom、耦合/末核、FoldOK、MainX、hDIV/InEta 与整除仍开放；III/IV 真正 b_x、比较对象、GeoOne/Row0b/VWin 仍开放。H 未无条件证明，Lean 内核重放和第211章反例证明项隔离未完成。


### v0.197 必要主链：晶体单位对数与耦合末两核（2026-11-25）

远端基线为 v0.196 的 [75a39a6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/75a39a617d6b03845435d97c709b1c2920d1bdc8)，不覆盖并行已完成的 FilInv、截断对数、普通 SmallDatum 与增长归一。仅原地修改两个正文文件和本台账，不新增文件、不新增编号章。正文实际提交 [6cfdd05](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6cfdd053e5d75c49f9f6876b7b188274b0a36cf3) 与 [d5a2f0c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d5a2f0c6f5c40e73c902d7480f4e144dd511e46b)，增加正文7308字符，5个显式命题/定理及两个耦合核的精确接合。

- III/IV：prop:bk-cris-tilt-log-548 以 θ 满射写 w=pa+z，z∈kerθ，除幂包络使 w^n/n! 整，(n−1)! 使对数级数在 A_cris 中 p 进收敛；prop:bk-tilt-unit-split-548 用倾斜域剩余域与 Hensel 唯一提升，取 x=ωx₁、固定 N 使 [x₁^(p^N)]−1∈J，g(x)=xe、e^sharp=1 蕴含 g(ω)=ω；thm:bk-cris-unit-period-548 给 b_x=p^(−N)log([x₁^(p^N)])，Frobenius 乘 p，Galois 差为 c(g)t。采用标准 Fontaine 周期环、对数相加及圆分对数性质；与既有 logzero-matrix、trunclog-supply、FilInv 接合，不再将 b_x 存在整体留空。实际 f₀^h=varpi x、相容根系、Core/比较识别、Hodge 修改、GeoOne/Row0b/VWin 仍未全部闭合。
- II/V：prop:arith-joincol-locsmall-708 由前坐标零延拓及投影证明固定列的 joinCol 保持局部支持、周期、大小界。firstCoupledKernel_finiteDatum_level_size 用真实 movedDatum、稳定子、liftFr 与前轮局部乘积，XiCpl1 周期 c=Tg₀g₁、大小界1；Y 任意。prop:arith-last-character-unit-708 由 qa 整及真实字符加法域 q^(−D)A 得 ψ(a)^q=1，任意复嵌入模为1。末核 locTop 非整矩阵两边均为零；全整分支用 locTop_congr，PhiTop 用 locSmall_phiGS，ftY 用字符单位模。lastKernelFiniteDatum_bounded_level_size 用平凡 tuple 的 twistPrimes 为空、TilOk、repY_int、tilFr_isLiftFr 与 locTop_tilFr；Y∈ybSet 为真实额外前件。XiCpl2 同周期、大小界1。三种 SmallDatum 的拼接在明确前件下重构，但 movedDatum、局部对称层、实际标架/repY、真实 BlockBound、FoldOK、MainX、hDIV/InEta 与终端整除仍开放。未重复一般小数据乘积。
- 本次固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 实际核读8个完整文件（路径相对于 src/Development/AbelianVarietyTheory/Proofs）：InertiaEigenvalues/TiltUnitTeichmullerPrincipalUnitSplit.lean 60413d687b3071350083d5e08ab21b6d37817f66；ExistsTeichmullerLogUnitBcris.lean 8e5ef8f2b98633c69102afaacc14df8b892a042e；ExistsAcrisLogOneAddStatement.lean 7fa4aa97f5d9860bf1db7377859e0f132846973f；ExistsAcrisLogOneAdd.lean 1bc9633bf6a31c902f5f75e050811889d94d0b12；IsAcrisLogOneAddAddOfMulStatement.lean 8bcc78b4003daf78dfc71d8c81443e17beaab0fd；DecoratedLatticeProofs/FirstCoupledKernelFiniteDatumLevelSize.lean dd7917493f35fc45fd61c9d9ccd4793baf5c0db8；LastKernelFiniteDatumBoundedLevelSize.lean 9f8f94991451de08b39000cf98201eb120054775；DivisorProofs/CharacterSumLocalConstantSeventh.lean 45ebe4c6f562ff27795e091c74ad50ec68a77baa。另核读 CharacterSumLocalConstantEighth.lean（主要证明段，blob e65d500f3da9c780f275bc4ca417d8361c28b4c7）。声明与证明体核读不是本轮 Lean 内核重放。
- 两个正文远程回读 blob 为 00da3b0ebd6e2227d6df06dc6d61c481aec8c484、64cbe80cb7387a284ec76f7aac7d396c138869c2，各8编号章；分别223、192个标签，无文件内重复标签，begin/end 计数一致，最新节所有 ref 在各自文件存在。仅静态预检。容器 XeLaTeX、latexmk 存在，Lean 命令不存在，本地无完整工程；git ls-remote 实际 DNS 无法解析 github.com，退出128；d5a2f0c 的 PR workflow runs 与 combined status 查询为空，不能证明 push CI 成功或失败。未获得新 PDF/log，未上传编译产物。保留 v0.196 的已知 CI 失败记录。不修改工作流及定时配置。
- 五板块：I 已有条件归约；II/V 扩展至耦合两核的有限数据拼接；III/IV 补晶体单位对数，仍需真实几何与表示、Hodge 修改及一致窗口；H 未无条件闭合。第211章反例证明项隔离、独立全传递 Lean 审计未验收。下一轮仅回链真实 locSmall_phiGS/movedDatum、repY_int、过滤修改及 GeoOne 的必要字段，不新增旁支引理文件。


### v0.198 — 真实对称层局部供给、非晶体扭曲格双向过滤修改（2026-11-25）

基线 [34457ca](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/34457ca79334053615bf694d273f38614d3f73fd)。仅原地修改第541–548章、第701–708章及本台账；新增文件0、编号章0。正文实际提交 [b3fa3d0](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b3fa3d027ec3548f80e65f56cc83aaa71e2a1b20) 与 [b6c586e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b6c586ea0fcc949a4dc6e60f27d5fc6b23c13189)，净新增两段正文共5541字符（另有段间换行），4个命题/定理。旧 prop:bk-pid-lattice-548、prop:bk-modif-fil-548、prop:bk-prism-nopole-548 直接引用，不重复证明。

- III/IV：prop:bk-twisted-hodge-frame-548，模均匀化元 ξ，AA'=p^(2k)I 与 A≡p^kΛ₀ 保证 Λ₀ 为 BdR+ 上可逆矩阵。Q₀=UΛ₀ 与同一表示 Hodge 基 Q_H 的比 Q₀^−1 Q_H 不变，引用 BdR^GK=K，统一清 p 分母得 C∈M_d(O_K)、β=p^−a Q_H^−1，Q₀Cβ=I，列、行过滤分别 h_i、−h_i。真实 h_i=H.p(i)−H.q 为整数。
- thm:bk-twisted-fil-transfer-548，先定 M 控制 U,U^−1 的极点，N≥N₀ 控制 Hodge 指数及 Q₀，再用既有普通修改得 X₀,X₀'；取精度 m=max(1,N+M) 的同一 Λ,Λ'。A=p^kΛ₀+D_m、A'A=p^(2k)I 给 p^k A'=p^(2k)Λ₀^−1−A'D_mΛ₀^−1。X=ΛX₀、X'=X₀'Λ'，XX'=p^(c₀+2k)E^(2N)I，两个误差均具有至少 m−M≥N 的过滤，p 为 BdR+ 单位。真实 Hodge、BK 系数提升和评价识别仍为前件；扭曲 Galois 无极点仍按既有半稳定整除及圆盘下降处理。
- II/V：prop:arith-phigs-small-708，实际 entB 是置换与 q 幂缩放后的格基矩阵；x→x+qz 使矩阵加 qZ。symPhiCond 的全项整、下方行除 q 整、初始列模 P 条件、后续块三角模 P 条件四项均不变；失败支为零，成功支 lamGvS 的超对角和与各子块、全方块行列式约化不变，有限群字符模1、unitV 零值和总化逆保留模0或1。PhiGS 得 LocSmall 三字段、界1。
- prop:arith-moved-locsmall-708：格稳定子下 h'^−1 x h 传递支持、周期；实际 Loc.om 的行列式局部单位令赋值尺度幂为1，剩余单位字符模1。omPhi_locSmall_sharp 由同一 HypS、BadPrimesSharp、cst.sharp=true、源五个秩条件与 I.Ok.stabG 接回普通 unfolded 与首耦合核；末端 PhiTop 复用 PhiGS。仍待 repY_int、locTop_congr、unfolding、相对指数、实际 BlockBound、FoldOK、MainX、hDIV/InEta 与最终整除。没有将局部数据供给等同整个真实核矩阵。
- 固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 实读8个文件（路径相对于 src）：Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/MovedDatumSmallTypePrimeAnyLevel.lean 2d3a207cfa814ac46c916280363f6880557ee9eb；DivisorProofs/SymmetricLevelTypePrimeDatumLocallySmall.lean 6598c0a3aaef6840a98b1a820caf8c8510aaa73b；DivisorProofs/CharacterSumLocalConstantFourth.lean 97fcfff8c1c0859cb5a57c0a282b9a58bbbbcadf；InertiaEigenvalues/ExistsTwistedModificationAtE.lean 016f7a347cd752f47039447dce9745ed0f6ca7e0；InertiaEigenvalues/ExistsModificationOfFiltration.lean 3278237a177b5597c0e8b7f2d52762becd6f8351；InertiaEigenvalues/ExistsBreuilKisinEisensteinLatticeBasis.lean d7e995e84373962506074eaa3c851ba0fb75ebbc；InertiaEigenvalues/BreuilKisinChangeOfBasisNoPoleAtE.lean a0d96e8a370c1572199e12de1996f356665a471f（上述缩写均承接 Development/AbelianVarietyTheory/Proofs）；Formalism/LocalToGlobal/Columns/ChainInstS.lean 3f4fbb16ac97fc2492fad3c7cd6e9b96beacbcd7。
- 回读两正文 blob ba2e691f851cf41286182cbb6dd098d721dbac08、42435495b9e48c39de2734acbef035c713134abc，各8编号章，分别226、195个标签，文件内无重复标签，新节环境栈配对且引用均在各自文件存在。实际容器重测 xelatex、latexmk 可用，lean 不存在，/mnt/data 无完整工程；git ls-remote DNS 无法解析 github.com，退出128。b6c586e 的 PR workflow runs 与 combined status 均为空，不能认定 push CI 成功或失败。未生成新完整 PDF/log，未推送编译产物；工作流、定时配置未修改。
- I 仍条件归约；II/V 真实 sharp 局部函数及移动格接合已推进；III/IV 真实扭曲过滤修改在明确 Hodge 与比较前件下接合。GeoOne、Row0b、VWin、终端 H、完整 Lean 内核重放及第211章证明项隔离仍未验收。下一轮只回链上述必要前件，禁止增设旁支文件。


### v0.199 — 真实展开归一化、局部指数、末核与几何包运输（2026-11-25）

基线 [2be1691](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2be1691c734190f6cc6d888acb0e9f0c8f753e39)。本轮原地修改第701–708章、第541–548章与本台账；新增文件、编号章均为0。正文实际提交 [5edc58b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5edc58bbc767d0e0542acfe8322ff384f17d082a)、[3a19ffe](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/3a19ffe4a3af5721a570799500346dacf76a83f0)、[90908a6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/90908a69ca3035967f8f60ce9cccc67c05343bbc)。新增正文7586字符（另有段间换行）、7个显式命题/定理，并补充 Plan.pack 的实际运输及依赖分叉。

- II/V：prop:arith-unfold-count-708 利用局部赋值在有理数上的限制，q 为 P 下方有理素数，q^c' i/q^A 整时若 A>c' 则 q^(A−c')|i，故可取坐标至多 q^(B+c')；不需要 q 为局部均匀化元。thm:arith-unfold-locsmall-708：F=|FC|≤ab，xx1 的自由项以实际缩放格条件限制；chArg 的附加列与行的缩放差1给 q·chArg 整，深度1字符为单位模。真实归一化 q^(−BF)（不是 q^(−B)）抵消 q^BF，得 q^(c'F)≤q^(c'ab)。非零支给原矩阵整性，零延拓整增量 qz 不改变 chArg，逐项保持周期。
- prop:arith-unfold-relindex-708 与 prop:arith-flag-congruence-708：q=qOf(P) 且 q∉P²，q 局部生成极大理想。旗标格的尺度指数为基础指数加0或1，故 qL⊂L_s⊂L、b_s∈L；g≡1 mod qL 与其逆同样保持各 L_s，向量差在 L_s，得到 K(q)⊂JGsym。稳定子正规化 K(q)。相同剩余矩阵的 M 中两元素之差属于 H∩M 的同一陪集；有限剩余域矩阵计数得 H.relIndex(M)≤q^(b²)，无需 H 正规。Loc.volN 的逆模界按源总化逆处理零分母分支，不宣称体积非零。接上一轮 XiAt 指数吸收，实际展开与局部指数的主要估计均已写出。
- prop:arith-repy-integral-708：Y=y+L 非空，qy∈L_P、repY−y∈L_P，故 q repY∈L_P，经实际 frsF 逆标架得各坐标整。prop:arith-loctop-congr-708：x−z=qW 且 qy'_j 整，末行字符参数之差为 eps·sum W_j(qy'_j) 整；两参数落在 q^(−D)O_P 的加法域，字符在整环上平凡，得相等。sharp PhiTop 的前部由 entB_top 与前轮 PhiGS 周期性处理；非整分支均为零。实际 tilFr 构造、真实标架运输仍需核验。
- III/IV：Plan.pack 在固定 Plan 上先选同一 gb、k、T，再把 CongP 经 h.cong 运输至 CongFor，保留 HasRoots、角色逆因子及有限异常集；HTFor 经 h.good、h.hodge、实际 sigma∘tau 与 hgb 系数限制运输至同一塔的 HOcc，保持 hvec_i=j+P.m(tau)。prop:geo-pack-quantifier-548 保持三个 PackEx 分支量词，特别是同一包的 H(v')∧C(w) 或 H(v')∧H(w)，及末分支允许另一个包 Q'。不将计划的存在当作已证。PlanEx 的15个记录字段、GoodOf/CongOf/SiteEx 直接调用，以及 Steps 的17个记录字段与 RepEx_core 的 KunnethLefschetz.Core 入口均记录。底层几何、比较、Row0b 与 VWin 仍待验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 实读12个文件全文或必要段（路径相对 src）：Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/UnfoldedEntryTypePrimeSupportPeriodSize.lean e808f9717d6cdbc014e4b13fb9096df0467aa151；Development/AbelianVarietyTheory/Proofs/DivisorProofs/CharacterSumLocalConstantFifth.lean bbfc5c47d03675495eaaff92f4fc5f346228117f；Development/AbelianVarietyTheory/Definitions/GlobalTwisting/IntegralGLSuccEmbeddingMemParahoricTimesPrincipa.lean 40bc534a6bddef6d75e783d632543653c9350182；Formalism/PeriodIntegrals/UnfoldEquiv.lean 65a85f1cc1628d3faf9900ac27e20afb6cc31d99；Development/AbelianVarietyTheory/Proofs/SatakeParameters/MemParahoricOfTrivialReduction.lean f6ce5b11289d1918c04716ff06bf976e189c6c2a；以下7个均相对 Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GeometricFlagBases：PrimeLevelLocalization/SpecTopHolds.lean 8cf10d013812af3c28862907cfbf0d62847dd302；GeometricRealizationOfWeightOne.lean a3966183e2d20f54fc7109a14dcf14979d89d8e1；PrimeLevelLocalization/ExistsUnitaryGroupDatumOfVectorExponentSpectral.lean c9f1a910b54570f9658168301a6f37141c2796bf；GeoOneOfParts.lean 3954be7d48aae14c9c362152bdb3fffdb968fa05；PackExOf.lean 760bbf58b01d01e4fbcea2f829564ab08e5bb621；StepsMain.lean 741722ffb47f56ad88d06182644eb441d1b096b6；RepMain.lean b8d451f004e10cb25a96f199e5a4e37cb36a65a7。
- 远端实际回读两正文 blob 3aaadcb4f5ef9ce7b741550400e10eb17978c60b、da40b3f233e3d751a5746274bdd9945e724203d7，各8编号章，分别228、202标签，文件内无重复；新增节环境栈配对、所有 ref 在各自文件内存在。实际本地 xelatex/latexmk 在 /usr/bin，Lean 无命令，/mnt/data 无完整工程，git ls-remote 返回128（DNS Could not resolve host: github.com）；90908a6 的 PR workflow runs 与 combined status 为空，不代表 push 编译成功或失败。未生成新完整 PDF/log，未推送编译产物。定时与工作流未修改。
- I 保持条件归约；II/V 新增展开、局部相对指数、末核整性与字符周期；III/IV 几何包运输及依赖追踪推进。剩余实际标架、FamilyTie/PeriodLattices/CosetRefinement、有限余类及增长、BlockBound、FoldOK、MainX、hDIV/InEta、GeoOne 底层、Row0b、VWin 与终端 H；完整 Lean 内核重放、第211章证明项隔离及整本编译仍未验收。后续严格回链，不增加文件或旁支。


### v0.200 — 半局部余类、Theta 重组及真实 BlockBound 的高斯/Fock 主链（2026-11-25）

基线 [793b0a7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/793b0a722431e4cba61924cc6b8259db614a8170)。仅原地修改第701–708章正文和本台账，新增文件0、编号章0。正文实际提交 [1ecb675](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1ecb67522819f2ca9a1df49b3935fae101f2d0b9)、[8498f9a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8498f9af470483fb093f2042cb33deffeb185c6b)。新增正文8132字符（另有段间换行），6个命题/定理。

- II/V：prop:arith-semilocal-finite-708 对 A⊂V（有限维有理空间）、nA⊂B，任取有限互异余类的提升生成有限生成无挠群 F，引用经典结构定理，rank F≤dim V，故余类数≤n^dim V；不把半局部群本身假定为有限生成。应用 A=c_A^−1 L、B=cL、n=c_Ac、d=[E:Q]ab，得实际商有限及 (c_Ac)^d 界。thm:arith-theta-regroup-708 用 cc'L⊂cL⊂L⊂c_A^−1L，支撑去掉 L 外的余类，L/cL 与 cL/cc'L 的固定代表元相加双射，Xi 周期和真实 IndAdd 给精确粗商重组，|R|≤c^d；不混淆大商计数和粗商计数。实际 thInd 由 IsLift 的同余不变性得周期。JetCConstMul.block 的 kerOf→标量·jetOp(J)→同一整函数 F 的所需多次数 jet→粗商表示→共轭增长，保留同一代数嵌入；两个 c^d 因子分别来自粗商计数及 torsionTranslate 单项表示。IndAdd、共轭整函数增长及实际代数 jet 的识别仍待验收。
- II/V：prop:arith-gaussian-jet-708 经典紧多圆盘 Taylor 一致收敛、角向正交、Gamma 积分和支配收敛给归一化积分 m!a_m，显式保证可积，不在全空间无条件换和积分。prop:arith-gauss-singular-708 取 a=N/(N+1) 对每项最大化 s^ν exp(−as²/2)，用 N log(1+1/N)≤1 得 e^(1/2) exp(sum ph/2) exp(−Q/(2(N+1)))；N=0 单独处理。thm:arith-scalar-block-gauss-708 结合 π^−1∫exp(−|z|²/(2(N+1)))=2(N+1)，有限线性性与固定块次数给 S² prod Ω^−N e (2N+2)^(2ab) exp(sum ph)，精确恢复实际 tmax。jetC 的阶乘和坐标尺度 cD r 不丢失。
- FockSubstLe 的 Hermitian 谱分解、降序奇异值、列式行次数支配→Abel 求和、坐标注入等距、det^e 的归一化不变及张量 Gram 半正定序均沿实际接口重构；guard a=b 时 e=0。prop:arith-fock-operator-dual-708 取 w=Jv≠0，D=||w||²(E'/E)||v||²>0，泛函 <w,q>/sqrt(D)，Cauchy–Schwarz 和点代入界给 scalar block 的前件，再消去 ||w||² 得 ||Jv||²/E'≤tmax||v||²/E。实际 NormFockLSqLe.blockBound 已找到证明体，不再只记录 WeightSequenceGuards.blockBound_iff；仍须独立验收真实 dualWeyl 生成、extremal 归一化、jetMap 空间识别及多次数运输。不是宣称完整实际 BlockBound 或 FoldOK 已无条件验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读16个不同源文件全文或必要段。路径相对 src/Development/AbelianVarietyTheory：Proofs/DecoratedLatticeProofs/ChainKernelBoundAtEmbeddingAnyLevelPrime.lean 2b2bd7a5380f854ffc8ff08041c87780bac4e801；Proofs/DivisorProofs/JetBlockBoundLeExpKernelBound.lean 74429a5fc5701543c45a4015a3033e6de107b6e8；JetCConstMul.lean f45b6aa3bc1a47a17e23c0f555d2a7b7c714d888；LatSumThIndRegroup.lean c2f66b57cb47213d6255c285810bcd3fc6889552；FiniteSemilocalHomLatticeClassesMod.lean 1635d6c580d820e24d8a888f7d27eb4e47ef0178；CosetRefinement.lean 3091ea607c065bc20ce080813020aa3f98483ce1；FockSubstLe.lean 09c400bc8a90eadf195fd1acffb37f721bc0b5a9；NormFockLSqLe.lean 4a7ab05b7f2ebfdedd74a4f65856e5831d3da4e2；WeightSequenceGuards.lean 67ab93105e886557d700d99ee407c8e36bf72753；BlockTheory/DivisorBase/PaddedWittNormSquare.lean 0a041bd49fcc3596471335113cf09d1ade754563（上述未带前缀的7项承接 Proofs/DivisorProofs）。路径相对 src/Formalism/ThetaSupremumBounds：GaussianShiftBounds/HeightsoundOf.lean 062b9293cdfbb5f65c003132d088fd8dcd713430；GaussCoord.lean dff60debcc8c8c390f97dd3c16a80f970ba4934f；BlockIntegralOf.lean bdbbed884960d4d93867da455c5e7e3c61e9ce2b；FockJet.lean 0830489e764e4fa712ec0b87ee8cf8b6e71094b7；DominanceMono.lean fb8c88e7d121f6363d9a3661610b641fbd66d85b；LiftOperatorBoundOfFockJet.lean c0474d8e83c858a3ba51456ea8960c3f56119ef5。另外核对 src/Formalism/LogFactorialIndices/StatementSize.lean dbbb4d0978ba82681c77509f23db6492880bf24c 及 LogFactorialBounds/LogFactorialSandwich.lean bd2ec3fcc4d525a3a1a2289c47f9d098339327b4 的实际 ph=x log x−x 定义。
- 远端实际回读正文 blob 6e81a8122e40cdcf0456ac6232e2e0dbb91a704f，8编号章不变，210个文件内标签均唯一，新增两节6个显式命题/定理，环境栈配对、全部新增 ref 均在同一文件内存在。容器本轮实际检测 xelatex、latexmk 在 /usr/bin，Lean 不存在，/mnt/data 无完整工程；git ls-remote DNS Could not resolve host: github.com，退出128。8498f9a 的 PR workflow runs 与 combined status 均为空，不等于推送工作流成功或失败。未生成或推送新完整 PDF/log，未修改工作流与定时配置。
- I 仍条件归约；II/V 有限商与高斯/Fock 主估计推进，待上述实际对象及 FamilyTie/FamilyVectors、PeriodLattices、CosetRefinement、MeanPeriod、FoldOK、MainX、hDIV/InEta 的回链；III/IV 本轮未新增实质证明，GeoOne 底层、Row0b、VWin 仍开放。终端 H 未无条件证明。完整 Lean 重放及第211章证明项隔离尚未验收。下一轮仅回链实际必要输入，不新增文件或旁支。


### v0.201 — jet 目标空间、归一化族数域、周期格自对偶扭曲及细化（2026-11-25）

基线 [88cd752](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/88cd752246f1302cdd88e6497eefede77713c621)。仅原地修改第701–708章正文及本台账，新增文件0、编号章0。正文提交 [fd7499e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fd7499ee38d4b2a7376f271833946822eaecf994)、[30dcb89](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/30dcb89777a0686c8c953e269cd050a38dd5aa01)，新增6个命题，正文6275字符（含两节间换行）。

- II/V：prop:arith-jet-annihilator-708 对无限域上的有限向量值多项式，以目标空间的消去泛函和多项式恒等原理，证明每个聚合系数及任意 jet 加权和在目标空间内。实际 subD(sharp)、expL/expR、jetMap_ptTable、subOne_mem、substAdj_ten、coe_jetOp 接合；不再将任意 jet 的目标空间成员关系整体留空。实际 dualWeyl 生成、归一化与多次数识别仍需验收。
- prop:arith-family-coeff-field-708：F=cG、G 非零，所有 F 系数代数，G 的全部系数已有同一个数域 M，取一个非零 b_m 得 c=a_m/b_m 代数，M(c) 同时容纳所有系数。源 familyVectors 通过 vector_bound_link、exists_family_of_curve、theta_line、algTAll 的零平移供给前件。FamilyTie 末端用标准偶秩真空、二挠点模周期唯一性、实际移动真空、相对行列式理想 normOne 与角色值 Mod1All 运输，未把底层几何存在性视为已验收。
- prop:arith-aa-fg-unit-708：非零 t 清 AA 分母，以整数环 Noether 性得有限生成；t、u 在 P 为单位分别给 AA_P⊂O_P、O_P⊂AA_P。实际 aaX 由逆半不同理想与 cc 生成；PeriodLattices 其余真实字段为 delta 非零、嵌入非空、无共轭对、e_fixed 与 LaFacts；后两项需同一 ptE 拉回 B.latAll、B.thMoved_mem 及 KS 的自对偶、半字符和固定向量公式。
- prop:arith-twist-selfdual-708：正整数 c、e(P)∈{-1,0,1}、e(conj P)=−e(P)，实际局部格 c^e(P)N_P 得 cN⊂N_e⊂c^−1N，Hermitian 对偶在 P 取反共轭位指数，故保持自对偶。prop:arith-period-index-positive-708 以有限生成模的非零 t 商及自然满射证明相对指数有限且正；实际 perO 清分母及 halfAO/halfBO 的夹逼给 heisHyp_of 三个相对指数，仍需真实 half_periods_of_lattice、embH 及同一 Seam 识别。
- prop:arith-coset-indadd-708：细余类示性函数精确分割粗余类，经同一线性变换和共同尺度 k_D 得 Theta 细化；真实 ThDistC.indAdd_of 通过 IndTieD、onV、xiV、xiL 固定 D；InRange 在加 cL 代表元时保持。保留真实 IndTieD 的 liftIndep_of/refine_of，禁止从上一轮重组恒等式循环反推该输入。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，核读8个源文件全文或关键段：src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CosetIndicatorThetaRefinementProof.lean 686abfb2c5784790ce9c9a04c853bca922528b32；NormalisedFamilyPeriodLatticePropertiesHold.lean ca22db7c8f2abfa0e1ccb9b50f87df70aa2e174d；NormalisedFamilyEqTensorPowerVacuum.lean 5fa3cccbce4c55e1799eba58b72aa4c58aef20b5；NormalisedFamilyNonzeroThetaVectorsNumberField.lean 1794b6a227a1b802432064a817a559c31b28d282；同 Proofs/GlobalInterpolation/ExistsMulOfApprox.lean ba4408f11978ef9f3e23ca737e41c62cce545af7；src/Formalism/LocalToGlobal/KernelLattices/KernelLocalFactors/ThDistC.lean 1a1ed0f38a5546623449851874db6714277517b7、ColInst.lean（关键段）、ExistsIntegralMulOrderElement.lean 9808c9ed4a2614039ce01cd3b6f9bceacb1b25a9。
- 实际远端回读正文 blob 15b36e10a7097ea326832e22125214fc7f07533d，8编号章、218标签无文件内重复，新增两节环境栈配对且所有 ref 在同一文件内存在。容器实际检查 xelatex、latexmk 位于 /usr/bin，lean 不可用，/mnt/data 无完整工程；git ls-remote 返回128、Could not resolve host: github.com。30dcb89 的 PR workflow runs 和 combined status 均为空；没有有效完整编译证据，未生成或推送新 PDF/log，未修改工作流。
- I 仍条件归约；II/V 本轮推进 BlockBound 的 jet 目标空间与 FamilyTie/FamilyVectors、PeriodLattices/CosetRefinement 的必要局部机制，剩余实际几何真空、半周期识别、Heisenberg 尺度兼容、共轭增长、FoldOK、MainX、hDIV/InEta；III/IV 未新增实质证明，GeoOne、Row0b、VWin 仍开放。终端 H 未无条件闭合，完整 Lean 重放与第211章证明项隔离尚未验收。


### v0.202 — 半周期提升、Heisenberg 有限展开与尺度细化（2026-11-25）

基线 [6328874](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/63288749d3ac2d3025857cd27e8cfddd17a34675)。仅原地修改第701–708章正文与本台账，新增文件0、编号章0。实际正文提交 [fec93ab](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fec93ab6cae6b282b66b623faa21003a189c96d5)、[e10d13a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e10d13a6e470f3f15b3f260e3820ad52f0424808)，新增6个显式命题、正文9234字符（含段间换行）。

- II/V：prop:arith-half-lift-crt-708 在实际 perO 全格上用 Dedekind 模 CRT，对 S 取 a≡Dx mod D²M_P，对其余 D 的素位取 a≡0，令 s=a/D；于是 s∈A_D 且 s−x∈D homAt。S 空时直接取0。真实 AA_P=R_P 与有限生成 N 的局部分母统一给 perO_P=Hom(N_P,N'_P)，不假设 AA 在所有素位为单位。prop:arith-half-gcd-708 两个提升 s_i∈A_ci 的差在 c homAt，Bézout 给二者同属 A_gcd，差属于 A_gcd∩B_c；对 w∈A_g，w∈B_c 当且仅当其在 S 的局部格条件为 cM_P。由同一半字符表示及 B_c 上有限平均固定性接合 liftIndep_of。
- prop:arith-half-refinement-crt-708 对 c|D 的四个格关系逐位核对。取 CRT 元 ε 在 S 有 1−ε∈cDR_P、在共轭集合有 ε∈cDR_P，分解 y∈B_c 为 εy+(1−ε)y，得 B_c=(A_D∩B_c)+(B_D∩B_c)；另以 D 层同余构造 u∈M∩A_D 且 u−r∈B_c。使用 c^−1M_P⊂D^−1M_P 的正确方向；ε 只是局部同余元，不声称其在域中为非平凡严格幂等元。
- prop:arith-heis-char-refinement-708 由 B_1 自对偶及分解 B_1=(A∩B_1)+(B∩B_1)，判别 y∈B 与 A∩B_1 配对全整等价于 y∈B_1。过滤 SA 得有限商字符和为 1_{B_1}(y)|SA∩B_1|；核像公式给 |SA|=|SA_1||SA∩B_1|，严格消去归一化中的计数因子；过滤 SB 得 B_1/(Λ∩B_1) 的代表元。保留共同 C=vol^−1/2 vol/|SA|。源 rf_zero/rf_abs 经有限平均、半字符平移和细层代表元给 xiInd_c(s,z)=Σ_{t∈T_D}1_{B_c}(t−s)xiInd_D(t,z)。IndTieD 用同一 D 层提升、局部半格等价和示性函数周期逐项接回 xiC；接上一轮的 IndAdd。不从 Theta 重组反推 IndTieD。
- prop:arith-half-split-708 以 CRT 证明 M=(M∩A_c)+(M∩B_c)，由局部整性证明 u∈A_c,v∈B_c,u+v∈M 蕴含 u,v∈M；再由 M 自对偶与半字符配对整性给 SplitHyp 的最后两个判别。twist_homomorphism 通过有限生成 N 的 Hom 局部化与 AA 乘积生成交换给 perO(AA,N,twist_e N')=twist_e(perO(AA,N,N'))，用真实 LaFacts 供给三格自对偶和半字符。真实形式及 LaFacts 的几何供给仍为前件。
- prop:arith-heis-finite-expansion-708 固定 T_x=α(x)opU(H,x)，共同系数 C，G=CΣ_{y∈SB}T_yθ，I_s=T_−sG；B 上群表示与 Λ 固定性给 G 的固定性，A 上表示给 I_{s+m}=I_s；Λ 上实际 bracket 交换律与有限双和换序给 xiS=Σ_{t∈SA}Φ(t)I_t；(x,t)↦t−x 在 SX×SA 与 A/(A∩B) 之间给双射，保留共同体积归一化，得到 xiL 展开。真实 SplitHyp、LaFacts、opU 交换律的独立核验仍需完成。
- 纠正依赖区分：FoldOKC_outright 的实际直接入口为 FoldOKC_holds(FinLeviC_holds)，并非 Theta/IndAdd/BlockBound 的直接后件。InHHCut.foldOK_of 的三个输入为 PhProps、IFinite、PhReprod，后者在固定紧集 Ω₀ 上的再生界经非负积分集合单调性传至 Ω⊃Ω₀；IFinite 需实际基本域和重数积分有限性。NormExpSat_of_decay 另依赖 FundExistsC、OOIntAllC、OOFundIndepC、AmpWellDef、AbsConvT。后续沿 FinLevi、重数控制、WuDecay 的真实调用链；本轮不计 FoldOK 已闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读4个源文件全文或关键段，路径相对 src/Formalism/LocalToGlobal：KernelLattices/KernelLocalFactors/ThDistC.lean 1a1ed0f38a5546623449851874db6714277517b7、AlternatingFormStandardHermitian.lean bb9e38294a5e413ddc44bfd4cceb4e2a6db7b308；SiegelLatticeTheory/ClosedVolumeStatements/FullExistsTiedHolds.lean 6302361c2f36499674fb7351951e77ffac021819；SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/InHHCut.lean 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0。
- 远端实际回读正文 blob 9a71fea868088fff3badf0d135879cc5f5f48caa，8编号章、225个文件内标签无重复，新增环境栈配对、全部新增 ref 在同一文件内存在。容器本轮实际运行命令：xelatex/latexmk 在 /usr/bin，lean 无可执行命令，/mnt/data 无完整工程；git ls-remote 退出128（Could not resolve host: github.com）。e10d13a 的 PR workflow runs 和 combined status 均为空，未获得整本编译证据，未生成或推送新 PDF/log。未修改工作流或定时配置。
- I 保持条件归约；II/V 实际半周期、尺度细化及有限展开主机制已重构，待真实几何/LaFacts、半字符交换、共轭增长与独立 FoldOK 分支；III/IV 本轮未增加实质证明，GeoOne、Row0b、VWin 仍开放。MainX、hDIV/InEta、终端 H 仍未无条件闭合。完整 Lean 重放、第211章证明项隔离及整本中文 XeLaTeX 编译均未验收。保持原文件结构，不增设非必要旁支。


### v0.203 — 有限位 Levi 投影、真实幺幂强逼近与水平精度（2026-11-25）

基线 [4405685](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4405685708a1a87a221b6a044b9101b1185850cf)。仅原地修改第701–708章正文与本台账，新增文件0、编号章0。正文实际提交 [e0deae2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e0deae205d7f3be022bd6ce74291424294a99dd6)、[322be30](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/322be306b357971ae17cbd77a2bf50a48469162b)，新增5个显式命题/定理，正文6668字符（含段间换行）。

- II：prop:finlevi-orthproj-708 在实际有限 adele 张量环 R 上，利用 e_i,f_i 双曲配对、z 正交且 h(z,z) 为单位，构造 P。逐项得 P²=P、imP=W、kerP=span(e,f,z)、E₀^perp=W+E₀+Rz。实际 d⁻¹ 从非零有理配对的逆映入，不假定 R 为域。thm:finlevi-proj-factor-708：G 在 E₀ 的严格降阶差为幂零，故 G⁻¹ 仍满足旗标条件；G±¹ 保持 E₀+Rz 及其正交补 W+E₀。Gw−PGw∈E₀，全迷向及正交性给 H_G=PGP+(1−P) 酉性。PGE₀=0 给 H_G H_(G⁻¹)=H_(G⁻¹)H_G=1。U=GH_G⁻¹ 的三个真实 NfinU 条件逐一验证，H_G 固定 e,f,z，故经正规化得到 G=H_G(H_G⁻¹UH_G)。对应 FinLevi.SA.symm、SA.perp、SA.sub_PW_mem、SA.hA_H、Hl_comp、Hm_mul、HGf_mem、SA.nfin、finLevi_holds。仍需实际框架配对、sfin_iff 与张量嵌入的定义识别。
- prop:ndense-kg-precision-708 对真实 Lf 的上下夹逼 d₁L⊂O^n、d₂O^n⊂L，清除 x⁻¹B 与 B⁻¹ 分母 m_P,m_Q。若旗标坐标差在 g d₁d₂m_Pm_Q O 中，则 x⁻¹y−1=g d₁d₂T，作用于 v∈L 给 g[d₂T(d₁v)]∈gL。先得 kL⊂L；由酉性与真实 hhat 自对偶性得 k⁻¹L⊂L，从而 kL=L 和模 gL 条件。对应 cg_fmat_eq、cg_Lf_step、cg_Kg、level_of_close_element；精度与源一致，不将单向格保持冒充等号。
- prop:ndense-cayley-precision-708：N=2r+2，G_N(Y)=Σ_{j<N}Y^j，C_N(Z)=1+ZG_N(Z/2)。清 Z 与 G_N 分母 m_Z,m_G，L₀=2m_Z；取源 c'=2c m_Zm_G L₀^N。Y'−Y∈c m_Zm_G L₀^N O，非交换幂差恒等式逐项给 G_N(Y')−G_N(Y)∈c m_Zm_G O。再用 Cayley 差分恒等式得 C_N(Z')−C_N(Z)∈cO。此连续性对所有 Z' 成立，无需幂零；真正严格升阶后才将有限多项式识别为 Cayley 逆式。对应 SlabNDenseCong.cg_cay、cg_geo、cayley_continuous。
- prop:ndense-skew-precision-708：对实际 JB 与 JB' 令 A^sharp=J⁻¹A*J，Π(A)=(A−A^sharp)/2；同一反 Hermitian Z 的误差 Δ∈2c m_Jm_J' O，经 (Δ−J⁻¹Δ*J)/2 仍在 cO。若实际 Gram 及逆的非零位置级别互补，则 Π 保持严格升阶型，逐项核验级别不等式。整数子环的共轭保持来自生成元，素位2的因子2不得省略。对应 SkewHermitianApproximation 的 cg_approx_mat、cg_C_cT、cg_proj_map、skew_hermitian_approximation。真实 nDense_of 经 pattern_of_nilradical、cayley_inverse_right、topf_basis、KgOfClose、CayCont、SkewApprox，最后用 gA_GF/gA_ninf/nilradical_of_pattern/mf_gA 运输同一个有理点。真实 InPat 双向识别、JB_graded、Lf 自对偶及 topf_basis 仍待独立核验。
- 本轮直接复用已有 prop:scompact-source-cover-708、prop:ndense-nococompact-source-708、thm:wu-iunfold-majorant-708 及 thm:fold-poincare-l2-708，不重证一般紧覆盖、强逼近或折叠积分。InHHAlg.phReprod_of 实际用有限位紧开邻域 C 的正有限 Haar 测度将实位再生界乘入 1/μ_f(C)，及右角色单位模；此处已有 thm:fold-uniform-reprod-708，未另行重复。NOCocompact 的真实有理点识别、ClassFin、LatCount、WuDecay 等仍为必要未验收前件。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读10个文件全文或关键段；路径相对 src/Formalism/LocalToGlobal/SiegelLatticeTheory：HaarTransversals/UnitaryHaarProducts/FinLevi.lean a3bddcc84fa625f101b0efcb78743dcb759ebd3b、InHHAlg.lean a0818d20735e89ef490514da89a899443b6e90f1、InHHClosed.lean 24a3eabb2cf51ee02aef1287207af60e6bb3797a、RightInvOfLattice.lean 6bb9018fc9eea5ed616f7f62e502e6dfef0831b7、UnipFinal.lean b5699b7b1ae134f2b5c1253bd03fed89b1fae57f；ClosedLocalOrbits/GaugeLatticeShifts/SlabNDensePf.lean ebdd289bf36b5ca1f467fd7ddc63d007f143491d、SlabNDenseSteps.lean 9d83b08abbee7ad1747805c09042834dd17029e7、SlabNDenseRat.lean b855f29b13f9e91ad3b795eb2552cc433fc59797、SkewHermitianApproximation.lean 81e608f2490fc4f0c793d2f2f4300fb0497e51a3、SlabNDenseCong.lean 547af97ceaf4093d942388e6d40b0e5e4b25681a。
- 远端回读正文 blob 2b55248b06cde1804471f801cf1d137c25c9ed12，8编号章，232个文件内标签无重复；两新增节环境栈配对，全部新增 ref 在同一文件内存在。实际本轮容器检测：xelatex/latexmk 位于 /usr/bin，Lean 不可用，/mnt/data 无完整工程；git ls-remote 退出128（Could not resolve host: github.com）。322be30 的 PR workflow runs 和 combined status 均为空，未得到整本编译证据；未生成或推送新 PDF/log。未修改工作流或定时配置。
- I 保持条件归约；II 本轮推进真实 FinLevi 与 NDense 精度；III/IV 未新增数学证明，GeoOne、Row0b、VWin 仍开放；V 保留 v0.202 半周期与 IndTieD 成果，其实际几何和共轭增长仍待验收。FoldOK、MainX、hDIV/InEta、终端 H 均不宣称无条件闭合。完整 Lean 重放及第211章证明项隔离尚未验收。下一步以实际依赖中的 ClassFin、NOCocompact、LatCount/WuDecay 为先，并回到 GeoOne/Row0b/VWin 的底层义务；不扩充旁支文件。


### v0.204 — 局部参数强化条件与 VWin 塔层 ABound（2026-11-25）

基线 [1bf9239](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1bf9239b39c9bbf7f02278854d4fb0354569d2a1)。原地修改第541–548章及本台账，新增文件0、编号章0。正文实际提交 [b8b47aa](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b8b47aab8620d87897a0c855982c6bb33fbf4264)、[dc30031](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/dc30031feea5191480284e6e38ee818535b5e3dc)、[93a1e88](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/93a1e884a5a1bf61f9b2e5723426939ca427d803)（校正 HypothesesH' 为15字段）。新增7个显式命题，正文9012字符（含段间换行）。

- III：prop:rect-segment-extension-548 直接引用经典 Langlands 多段分类，在同一尖点参数 r 上取 r(first)((k−1)/2)⊗Sp(k)，结合源特殊段的权重 j−(k−1)/2，得到各 term(j) 的特征多项式乘积；首一多项式次数与 HasSupport.sum_fst 给秩，空段秩0。中心角色字段保留 absCentral 与 GoodCusp 下的 central 之别。对应 exists_isLExt、ExtDim.charPol_seg、dim_charPol。prop:rect-asym-inj-548 以 f(Δ)=(r(first)((k−1)/2),k−1) 的多重集唯一性及右侧 GoodCusp 的非对称单射性，用支撑上的左逆回收多段及重数；不将 charPol 等式替换为带单值算子的 WD 等式。对应 ExtInj。prop:rect-wild-depth-548 用首一因子整除 (T−1)^n、有限惯性像在特征0可对角化，给驯分歧与支持参数驯分歧等价。ExtDepth 的正向另需真实 depthZeroSupport 与 GoodSeg；反向不动点需要 DepthZeroInduction。TypeIff 两向的 ine_lift、积分近似剩余单位、同一 R 与限制标量保持惯性均逐项对应；真实 resEx、类型和 Artin 归一仍需验收。RecTExists 十二字段的 artEx/cuspEx/extTw/extDual 等实际供给仍开放，不声明 Row0b 已证。
- IV：prop:vwin-cyclo-generator-548 引用主单位群结构，在 HasMuQ 及实际 cycRange、muQ、qExp 条件下取 u∈U_c\U_(c+1)，v_l(u−1)=c；同一 γ 是分圆像生成元，不是整个绝对 Galois 群生成元。prop:vwin-dual-mod-ell-unip-548 对有限 D[l] 取局部幂零指数最大值 k，转置给 (T−1)^kX 消去 D[l]；通过 ℓD 上 f(d) 的定义及可除模内射性扩张，得属于 ℓX。限制映射满射、核 ℓX 及 X/ℓX 有限亦给 D[l] 有限。对应 DualUnip/TorsFin/DualDiv 与 XUnip，真实 dinfNil 仍为前件。prop:vwin-centres-uniform-548 固定 j0=jZero(l,R)，u≡1 mod ℓ 使 u^eT 保持模 ℓ 幂零；生成元满射提升 T^(ℓ^j0) 及余核长度不增，真实 detBound 给一次选定的 s_i，growth 给 L(e,m)≤L(e,j0)+R(m−j0)_+；得到 R(max(m,j0)+c+B)，中心不随 e,m,L1,B 变化；在 N∞ 中运算，不做无穷相减。prop:vwin-abound-transport-548 以同一 γ、T,u 的 Descends 精确长度等式，结合 j0 层 shaLen_eq_shaInv、Poitou–Tate 及 Sha2Zl 单射，得到 shaInv(L1,ℓ,e)≤VLen(D,e)+R(m−j0)_+ 和统一中心界。对应 ABoundOfIsTower、ABoundOfDescends、ExistsCentresLevel、ShaLeV。真实 detBound、growth、ExistsDescends.step0、TateLimit 识别仍待验收。
- VWin 真实接合：TopMainZj 的四组输入构成同一 hN；PublishedHypothesesFromPatching 构造15字段 HypothesesH'（非14）；WindowBoundOfLiteratureLevel 从 hH 给 LemmaK、ends0、CountI/II/III/V，HVCore.of_four_alt 以同一 TowerBound/Ferrero–Washington 供给 BConst，Ct=401，另需 ThmBcFree、CountZ；CountIV/CountVs 在 JointWinOfCounts.pointHV 内部。直接复用已有第547章的 ThmBab、统一异常集合与窗口选择，避免重复证明。baseChangeN、descWeak、实际计数及 VWin 完整供给仍开放。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，核读26个源文件全文或关键段。下列路径相对 src/Development/AutomorphicArithmetic：Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean f769999ac5e49241993e5efbf81e4d2cded18acd、GaloisRepresentationsOfThetaLift.lean 869a5e68fcff90c1ee29a6dae75594ed8a59ada9；Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean 0a1eab0eb68defc45b4e62d19fbfd01dad459344；Foundations/BaseChangeIdentities/DefiniteNHolds.lean a24134a3b69976294aaf3b126c5b8fff83dd67de；Foundations/LocalLanglands/LocalCentralUnits 下 RecTExists.lean 268786576f96cb5a2cea5fab2da4cf4f291c1116、ExtInj.lean b5b50a203b3a0a62cb982835d6fc46b6332a183d、ExtDepth.lean 8ca7e21f71c14812b09300d03a4f23c155dd9a93、TypeIff.lean 66486e8cde481d31df09d42f1eac000443e34b11、ExtDim.lean 52434366fe702f34cdea4c0febfb97794ebcb57f。AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases 下 TopMainZj.lean 23b7a05606074da30e6f8eb3b3821e877a968d3e、WindowBoundOfLiteratureLevel.lean 01c499108485b16d33791a9e46fbb1e2af865522、PublishedHypothesesFromPatching.lean 8a57b35c343ed717c225b04710c835f102deaa3b、HVCore.lean f4b900eb48df14f16eea03d08b7d9ef077f3d4a1、HVFinalU.lean 03a1a89bfd216d404766ac95c0a6c6e11e307b0c。AutomorphicVarieties/LayeredIsomorphisms/ThmBabOf.lean d4b0c37c79996fca0b0d30fb53fe798eceb90cff；HeightAndVanishing/JointWinOfCounts.lean 2f86e49421d870aa158af11ad1388da80b5d70d1；AutomorphicVarieties/AdditiveValuationNorms 下 ABoundOfIsTower.lean 3d78ba73d9e3b0373d40aa43062bc48b12b07e09、ABoundOfDescends.lean 7b5f2da8824b3e1cd85b5c1b46fd02ed1ef00df3、GenLevel.lean 82f8780e86491ee9376dfb50a6be7592fe4c45f1、Descends.lean 6771b1273de94a05686413e0c8ccc8b2f06882b6、XUnip.lean 5999c2d49d1207b3700bba87be1b1c0d395cf47d、ShaLeV.lean 6af293f1ba30d7aab77ac39a9fa5a3524b1cc434、DualUnip.lean 0cb36fabbb065d3fc9428773d15de64157467540、ExistsCentresLevel.lean 42c340126cd2d651603c6abbb30607cb2c3991dd。另两项相对 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues：LanglandsExtensionUniqueOnCuspidal.lean 360f7010306d46381a1cc4fd5f0a1599a92d8405、ConductorRecCompatible.lean ef99a825d326b590ffa95ee609c19bf7c03f03bd。
- 远端回读正文 blob aa60b697a01348929f1127a4100d6a7547f3418a，8编号章、237文件内标签无重复；新增两节环境栈配对、全部新增 ref 在同一文件内存在。实际容器检查 xelatex/latexmk 在 /usr/bin、无 lean，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com、退出128。93a1e88 的 PR workflow runs 及 combined status 均空；未取得整本编译证据，未生成或推送新 PDF/log。未修改工作流或定时配置。
- I 保持条件归约；III/IV 本轮推进 RecT 强化与 ABound 必要推导，GeoOne/Row0b、VWin 仍未整体闭合；II/V 保持已有进展，本轮未新增数学证明。终端 H、完整 Lean 重放、第211章证明项隔离及整本中文编译尚未验收。不以新增篇幅替代实际闭合。


### v0.205 — DetBound、Growth 与分圆塔下降的必要证明（2026-11-25）

基线 [fd3c5a0](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fd3c5a099bde1c89d6dad88abce80036a91fc26f)。仅原地修改第541–548章正文及本台账，新增文件0、编号章0。实际正文提交 [96f5254](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/96f525488b2bb7e6db50f3557c906197432645d3)、[b0124e5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b0124e514769a292aa24dee127c652135eec73c6)，新增8个显式命题/定理，正文8891字符（含段间换行）。

- IV：prop:vwin-padic-ball-centre-548 对 IsLevel（c≥1，ℓ=2 时 c≥2），引用经典 LTE 精确距离，单位 p,q 满足 |p−q|≤max(|pz−1|,|qz−1|)，|z|<1 与 ≥1 分支分别处理。半径 r_e=ℓ^(j+c)|u^(ℓ^j e)z−1| 的闭球族，任意有限子族取最小半径球心给公共点，利用 Z_l 紧致性选一次中心 s，包含零半径分支，不要求 z 在基域。对应 ball、helly、lteNorm。thm:vwin-detbound-548 以代数闭包特征值按重数分解 det(aS−I)，乘非负范数界得精确 v(det)≤Σ(j+c+v(s_i−e))；某中心等于 e 时右边无穷，不声称行列式非零；否则严格正。R=0 空积。Smith 标准形给自由模余核长度，实际生成元满射诱导余核满射；不假定矩阵可对角化。对应 detFactor、detBound、normVal、exists_centres_level。
- prop:vwin-growth-step-548：w−I 映入 ℓ²X 时 Q=Σ_{i<ℓ}w^i 满足 QX⊂ℓX、ℓX=QX+ℓ²X，由 Nakayama 对有限生成 ℓX/QX 得 QX=ℓX。置 U=(w−I)X，(w^ℓ−I)X=ℓU，短正合列给长度增量≤dim_Fℓ(U/ℓU)≤R，后者为 X/ℓX 的商。不除端同态以 ℓ，不假定 X 无挠，包含扩展长度情形。对应 ImportsMore.step 的替代纸面证明。thm:vwin-growth-548：模 ℓ 幂零及 dim≤R 给 (g−I)^R X⊂ℓX；k=Nat.log_l R+1，模 ℓ Frobenius 给 g^(ℓ^k)−I 映入 ℓX；二项式展开再升一步进入 ℓ²X，后续幂保持；j0=k+2（源 Nat.log_l R+3），逐步累计；m≤j0 用像包含与余核满射。R=0 单独处理。对应 growth、unipPow、powIn、mono。v0.204 统一中心所需 detBound、growth 的两个额外估计已获得纸面证明；并非完整 Lean 独立验收。
- prop:vwin-cyclo-restrict-548：在实际 HasMuQ 分圆塔内，P 为无限主单位群，e≠0，Q=Q_l/Z_l；引用经典连续膨胀限制及 cd_l(Z_l)=1，p^(−e)−1 非零且在 Q 上乘法满射，H¹、H²(P,Q(−e)) 均零。限制到分圆核给协变同态；ℓ 上方分解群分圆像开，局部限制单射；S 外惯性在分圆核中，消去条件由闭正规生成及连续性使余圈下降到 G_{F,S}，不把 S 外整个分解群误作消去条件。对应 resInfInj/resInfOnto 的经典替代证明；保留实际 D.S、D.A、D.hA、D.hchi、placeDict、XDual 等识别，未把普通上同调同构冒充真实 LData 已构造。
- prop:vwin-invariant-cyclo-548：每个 d 被某主单位水平的原像固定，γ 的分圆像稠密生成 χ(V)，则 D^V=ker(ρ(γ)−I)=ker(ρ(γ⁻¹)−I)。对实际 dTw(e) 用 dinfNil 的稳定水平、dinfTors 的 ℓ^r 扭结和 max(n,r)，保持同一元素；IsGen 并非绝对 Galois 群生成性。prop:vwin-dual-coker-548：Q 内射，限制到 ker f 满射，消去 ker f 的映射在 fD 上良定义后延拓，故 coker f*=Hom(ker f,Q)。有限组成列对偶保持长度；无限长度用 Q 余生成元分离商中非零元，反向消去子模给任意长严格链，故均为无穷。对应 CokerDual、LenDual、DualKer。实际 xTw(e)(γ) 是 dTw(e)(γ⁻¹) 的转置，符号不可遗漏。
- thm:vwin-descent-glue-548：同一代数闭包中 IsLayer 的次数 ℓ^m 与分圆主单位子群指数识别 G_{L1}=χ⁻¹(U_{c+m})，γ^(ℓ^m) 的像生成；分圆核保持，dinfTransport 识别实际 XDual 局部条件。限制同构、扭曲不变元、对偶余核及 shaLen_eq_shaInv 给真实 shaInv(L1,ℓ,e)=length coker(xTw(e)(γ)^(ℓ^m)−I)。对应 ExistsDescends.step0、Imports.desc、LayerUniq、LayerGen、ShaDGen、CokerDual。实际局部运输、dinfNil/dinfTors、shaLen_eq_shaInv、LData 构造仍待独立核验。与前轮 ABound 及本轮两个估计接合，不宣称 IsTower 的存在或 VWin 已闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读21个文件全文或关键段。路径相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties：AdditiveValuationNorms 下 DetBound.lean 5008e9194b14974584d640b945ba3ef4d9bab291、Growth.lean b7342ae414e9c24a16208de8f202028ea935bd61、PadicUnitsDistanceLeMax.lean c5e8ab6c43efbb525056da4f13d1f14684bfeadd、UnipPow.lean e3b369abef9f63513b737c8cea6221e876f4ea6a、PowIn.lean 4c847dbcf01232fd8023e9d6bb3569de6a91a8d2、CokLenLeOfRangeLe.lean cfb4fbb3ffcd97668a249c63397cf01f5a7a6115、LteNorm.lean d0e17e86d9f09a7c51f5e97a17f9bd684914fc13、Helly.lean 867fa638842ecee71a4dfb4ff54c62ed52819fd7、ImportsBis.lean 50fae2febb0c5eb2ace8d78fbe907f800a8736a6、ImportsMore.lean 1a12cd947576a41a9232823db62df0c115592e9d、DetFactor.lean ea263cef59a430a98717202b40ce6dafbdeaaf0f；NumberFieldTowers 下 ExistsDescends.lean a59ab5ad148624635677ffa237c398a7d6088c12、CokerDual.lean 4f682cdfcc3fce6de70dcd5225b31e223f2326a4、LenDual.lean ac00d275918baf4a0addd8d278a568238a3fe802、ShaDGen.lean 5f890ec37194d3c09d2d605c007b50fca5f8c92a、LayerGen.lean a2193041be1519640652b7b301d5282f46524f8f、Imports.lean 40d1ce8911fb0c65579d242f38dbd4c580a1c26f、LayerUniq.lean 52585a3817ddc7b790aef590e81ec868eb0c5e9e、XTwApplyApply.lean 948958d1b327d9da5f24e7b50e69d2e8dded4add；GaloisLibrary/KummerTheory 下 ResInfOnto.lean 3a1d5391df4c5d31f1e744ded68189ecbab37918、ResInfInj.lean 9feb99ed3dcf5565bb3df636a9b57c1df79057d3。
- 实际远端回读正文 blob 5b8a9d0a1fd33ac8dda928aec4ff0595779d92c3，8编号章，247文件内标签无重复，新增两节环境栈配对、全部新增 ref 在同一文件内存在。实际容器命令检测 xelatex/latexmk 位于 /usr/bin，Lean 无可执行命令，/mnt/data 无完整工程；git ls-remote 退出128、Could not resolve host: github.com。b0124e5 的 PR workflow runs 和 combined status 均为空；前者仅覆盖 PR 触发，不代表 push 编译成功或失败。当前工具没有可用的整仓归档下载或工作流直接 dispatch 入口。未生成或推送完整 PDF/log，未修改工作流、定时配置。后续若获得完整工程或本次 commit 的有效编译产物，应再验收。
- I 保持条件归约；IV 本轮推进必要 DetBound、Growth、Descends；III/II/V 保留已有成果，本轮未新增其独立数学证明。实际 IsTower、CountI/II/III/V、GeoOne/Row0b、FoldOK、MainX、hDIV/InEta、终端 H 尚未无条件闭合。完整 Lean 重放、第211章证明项隔离、整本中文编译仍未验收。继续冻结无关旁支，不以新增篇幅替代闭合。


### v0.206 — MainX 双步归纳及 hDIV/InEta 的统一数值接合（2026-11-25）

基线 [dd002eb](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/dd002ebcf3a4680812e6c68ce3b58d55c0862f11)。原地修改第701–708章正文与本台账，新增文件0、编号章0。正文提交 [2697019](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/269701905d35905fdf490dcb593da432b45189ea)、[f8626bc](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f8626bc42dc2a3898fa3ed4bc3474c024fe9047c)，新增6个显式命题/定理，正文7951字符（不含首部换行）。

- V：prop:mainx-common-combination-708 对固定 P1,P2 及实际光滑向量测试，ValMove/TwoX/PerSum 给共同有限支撑、共同系数 co 与共同 sm(v'')，经有限双和换序将上层零关系运输至下层。普通步 ht.io 两次及 liftS 线性性给 J_j=cI_j cI_(j+1)；ValMove 选 C，TwoX 选 co，RealTransSm 选 sm，三者均不能随族指标 i 重选。末步 ht.ioT、ValLastX、TwoX、PerX 产生共同 a_y b_y；perT 的积分交换须用末端紧商、连续自守性、实际 volT 的逐项可积性。对应 stepX_of_laws、lastX_of_laws。真实 DoubleStep、周期密度、biAction、Fock bounded degree、liftSum、RapidVal、PerSum、ValMove 等供给尚需独立核验。
- thm:mainx-double-induction-708 固定 m=2n+2，V_j=cV_j cK_j cK_(j+1)，J_j=cI_j cI_(j+1)，W_t(k)=prod_{l<k}V_(2l)，I_t(k)=prod_{j<2k}cI_j。由 stabS、stabK 两次得 up(k)ψ∈Ram(2k)。普通归纳以 2k+2ρ+2=m，StepX 将 k+1 层上升复合移成下行 io(2k)io(2k+1)，β 改乘 J_(2k)，余秩变 ρ+1；空积和递推给 I_t(k)。最后 LastX 先消末两步，普通归纳取 k=n、ρ=0，cTop=W_t(n+1)cP、cBot=I_t(n+1)，dn(2n)io(2n)=dn(2n+1)。对应 MainXOfStepXLastX.up_mem/up_ind/mainX_of_stepX_lastX；mainX_of_lawsX 先供给 TwoX、RapidVal、StepX、LastX，不能反用归纳证明其前件。
- prop:mainx-local-unit-ratio-708 由复嵌入单射与实际 UnitRatio，a^N=r∈Q×，N>0；最简分数的分子分母素因子避开 w，赋值为0，故 N v_w(a)=0。RelOfLinks 选 U=S_0^-1、r=r_0^-1、c_t=cTop(t)s_0/cBot(t)，由 hIs、RatioQ、LinkComm 保证非零与范数比例；c_t/c_mu0 中 s_0 消去，ServedQ 及上述命题给真实 UnitC，不是 |c_t|=1。LinkOnto/Down 选 G0/G，Bool 两项系数 α/cBot(mu0)、α'/cBot(t)，LinkComm/Tail 给 top 零关系，MainX 归纳与 LinkZero、非零 cBot 消去给 d.Rel(U,c)。真实各 Link、RatioQ、ServedQ 与 LawsX 仍为前件。
- IV/V：prop:divinN-vv-record-708 从实际 VVle 的有限长度及有限素数集 logℓ 加权上界，经 NData.sha_eq 对同一 what2.shaLen 逐项运输，得非负 vvTerm 可和、tsum≤B 及 ShaFinOdd。先排除扩展长度无穷，再使用 toNat，不能反向从总化值推有限性。thm:divinN-hypV-scale-708 取 y=x^eps≥1、b≥1、B0=fmby、Nc≥0、V≤sqrt b≤b≤B0；LinkN_at 的 C(fmby²+(log x)²Nc)+V，在 (log x)²≤y 和 dZ0=D0 下至多 (|C|+1)y(B0+Nc)，保留 C 可能为负。实际 divinN_of_hypV 对同一个 Fm 取 max(max(x1,x3,x4),x6,Fm.x1+1)，所有 i,j 共用阈值，Ce=|C|+1。引用经典 log x=o(x^(eps/2))，不重复一般渐近理论。
- prop:divinN-ineta-transport-708：D.plEq 的逆为单射，TieTwRec 保证 Tw 的像包含于 supp.filter(muAt≠mu0)，NumTie.etaJ 与 etaJ_ramw 给同一逐项 lw·etaJW=lwP·ramIdx·etaJ(i+1)，非负子集和不增；i∈Fin m 且 m=D.R.m 保证 i+1 为合法升阶，hDIV 与 D0=dZ(mu0) 给 InEta 的 bd_i D0。三侧 inEta3_num 使用同一 A3.indefDown/fam3.toSub2。ZscOfNum.inEta_bdOf 在 D0>0 时定义商给等式，但不能自动得数值预算；与统一 bd_i 不混用。公共 dgOf 必须保留真实 lcm 与对应 DGamSize。DesWin.topDesWin 的族 hDIV（LinkDIVt）与 inpAt_of 的逐阶 hDIV（DIVinN_at）不同；真实九 Closed 条件先共取 ε1，再和设计 ε3 取 min，先 K 再共同 Fm/CH/hT/hDG；aD 接收 aE 与 divinN_of_hypV，得 hD；aR 和 hD 等供给 LinkMu，最终 aGL 接收共同五项记录。仍需真实 HypV、LinkN、NumTie、TieTwRec、秩等式、LinkDIVt、最终整除。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读14个源文件全文或关键段。路径相对 src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs：MainXOfStepXLastX.lean 7ec466804ad1a4771805022424cefd2fd58de0b1、SeesawTransportRelationsOfFamilyLaws.lean c2807df221738fd506bc405fa8588248d1f6f63e、RelOfLinks.lean 546a6dc0cafad41db9c88130db105241a824fd02、SeeSawDoubleStepLinearRelationsPeriodsStatement.lean c3d00459c11d538f51d45f7eeea5c2ce96833168、SeeSawLastTwoStepsTransportLinearRelationsStatement.lean d6c0fd30298ca1980ffae54a2ce6b1cb26946b5b、ValuationEqZeroOfRootOfSUnitRatioStatement.lean 626573ad916eacd3896db4785627791de729609d、ValuationEqZeroOfRootOfSUnitRatio.lean d541a8b3a5d04949578e0c777a522c05923351c8、SeeSawDoubleStepLinearRelationsPeriods.lean 5b611d478b863543d639689d34879923013cab44、SeeSawLastTwoStepsTransportLinearRelations.lean 0517d26c1442c584b34ee5231da55ac7eac36803；src/Formalism/LocalToGlobal/Divisibility/SumLeEtaSumNum.lean 987d8673801a917690bbd3ab5c376bd74bb9a07c、ZscOfNum.lean 0465c124d0685660e7056f3d7e4423416e19ec4a；src/Development/AutomorphicArithmetic/CharacterBoxes/DivinNOfHypV.lean 5321920359316653b7627951429a6d7555c311b0、DesWin.lean 94820ef32775f43f41c61da2b892a121d0549b86；src/Formalism/SharpRestriction/GlobalTheoremInputs.lean ba31f5120ed089d48968754ae577427912d467c5。
- 实际回读正文 blob ccdfbd108200955ee5a0a1075aa118dae5f6a27b：8编号章、240文件内标签无重复；两新增节环境栈配对，全部新增 ref 在同文件内存在。容器实际执行 xelatex/latexmk 路径检查（/usr/bin）、lean 不可用，/mnt/data 无完整工程，git ls-remote DNS Could not resolve host: github.com、退出128。f8626bc 的 PR workflow runs 与 combined status 均空，前者不覆盖 push 工作流；未取得整本编译证据，未生成或推送新 PDF/log。未修改工作流或定时配置。
- I 逻辑条件归约保持；II/III 本轮未新增独立证明，IV/V 推进 MainX 归纳与 hDIV/InEta 精确条件运输。实际 FoldOK、GeoOne/Row0b、VWin、MainX 的底层周期密度与族数据、LinkN/LinkDIVt、最终整除仍待验收。终端 H 未无条件证明，完整 Lean 重放、第211章证明项隔离及整本中文编译尚未验收。不新增旁支，不将局部纸面证明冒充整体闭合。


### v0.207 — LinkN 切除格误差回传及 MainX 的实际周期密度（2026-11-25）

基线 [a26f769](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a26f769f0aa63e8e25b4da910e074e0d0cc34f4b)。原地修改第701–708章正文与本台账，新增文件0、编号章0。正文提交 [8d1a4a6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8d1a4a69417a24761385e8d9a54a13d3cbf5b1bc)、[443b983](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/443b983ab6384797be7b2ebf0636fb64cca0226b)，新增7个显式命题/定理，回读新增正文9191字符。

- III/IV/V 交界的 LinkN 必要运输：thm:linkn-cut-lattice-length-708 在实际有限 Hecke 特征空间分解、切除 q 的核与整端同态 α 条件下，U=V_Z∩(L+V_(X\Z)) 为 L 的投影全格，L0=L∩V_Z；两商有限长度，不假定原 M 自由。q 诱导 Φ:U/L0→U'/L0'，对核元素由 qu∈qL 取 m0，α_K(u−1⊗m0)=0 给 Au∈L0。核在 U 的原像 P 为有限自由模、秩≤dim V_Z，P/AP 满射到核；长度可加性得实际 length_le。特征分离元相乘与分式域除以非零值构造坐标幂等元，保留 qK_eq_zero_iff、map_sum_le、Good.op 真实识别；分式域幂等元不自动给整端同态的精确分母 N。
- prop:linkn-cut-local-708 对实际 N=restRowsFiniteGroupCard>0 的保留位置调用上述长度界，lenUnit_natCast_le 控制归一化长度为有理素位赋值；不保留位置由 Good.keep 得 Zgood 为空，etaLoc 为0。用 etaJ_tie、locs_mem、w_l 重编号，得到 etaJ≤etaJ_cut+M(j,w)v_l(N)，其中 M 是实际 multiplicity 双和。真实 MultLe 与 adm3 将其控制在同一 dZ0，不从普通维数直接推断。prop:linkn-cut-budget-708 以 TwistedPlaces 的有理素数权重均值和整数素因子分解得 Σ a_w v_l(N)≤log N；原族 etaSum≤cut etaSum+dZ0 log N。由 admissible_parameters_family_const 的 log N≤C1 x^C1 x^eps、x^C1≤exp(x^eps)、y=x^eps≥1、f,m≥1 得 log N≤C1(fmby²+(log x)²Nc)，故原 LinkN 常数 C+C1。源 gd 保持尺度、秩、vvTerm 及有限性，统一阈值 max(max(x0,x1),max(x2,Fm.x1+1))。LinkNFam 从 Hypotheses2 先取 C,CT，再逐 x,i 选同一 CutD（非法区间用 CutD.all），Good/NormChoiceFacts/Tie4 及 hEx 给 FactsFAlt，twGood_gd 和 at23_family_alt 供给切除族 ConclF→LinkN，再回原族。实际 CutGivesAlt、hEx、局部界及 MultLe 仍待核验，不宣称 LinkN 已无条件成立。
- V：prop:mainx-kfinite-analytic-708 将 Sobolev2 的有限 Lie 字范数控制通过 Hahn–Banach 写为 Hilbert 连续泛函与导数的复合；Ad(exp(−tX)) 在有限 Lie 基展开，导数保持 K 有限，Harish–Chandra 解析性给 F(t)=λ(π(exp(tX))v) 实解析；各阶导数在0由 K 有限消去条件为0，解析恒等定理得全实线为0。实际极分解与紧群平移给轨道消去，Std.eq_zero_of_orbit 的光滑循环判别才返回所有光滑向量，不能用 Hilbert 范数循环性替代。保留真实 Std、fr_unit/fr_gram、SmoothCyclic.sm_eq 及 HarishChandraModules 字段。prop:mainx-separate-density-708 对允许任意光滑因子的有限集合逐步归纳，逐因子 Sobolev 条件将 K 有限消去推广至所有纯张量，再用代数张量张成；有限和通过拼接 Lie 字表及最大常数保持 SepCont。thm:mainx-double-span-density-708 先固定 P1 对 B(P2) 的像使用第二个 ItSpans，再用第一个 ItSpans，最后逐因子密度；实际 Λ=Σ_i α_i Σ_a Σ_g e_ia(g)L_iag 的右平移 Bessel 泛函由 SobolevSepContinuous 供给，CC 的 MultT 字段给连续自守性，有限平移组合识别 Λ=Σ α_i perF_i。对应 perF_rel_of_steps。
- prop:mainx-common-quotient-708：有限非空族取紧开群交 K 及有限并胞腔，非零组合至少一项非零；空族直接零。LocFin 中实际两个 Weil 因子 a^−1,a 经 Chain.hand 双线性抵消，flatBF 全零给 integrand 零。对固定中间变量先合并内层 IsQuotIntL1 见证，再合并外层，得到 Iter2 的有限线性组合；不在未证绝对收敛下交换 Fubini。有限位逐点零关系经相同线性组合与实际 quotient_integral_vanish_of_iterated_finite_integrals 给全局消失；真实 DoubleStep、Haar、无限/有限位分解、jac/bes 商条件及局部零关系仍需验收。对应 invsupp、vanMany、quot_lin、iteratedQuotientIntegral_finite_linearCombination。与 v0.206 双步归纳接合但不自动供给 MainX 的所有输入。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读9个不同文件全文或关键段：src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkNFam.lean 7736820ea41cec3612f0a81ca6b20e2c1a23f26a；src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/HeckeGaloisCriteria 下 LinkNOfGd.lean 7ba64525540656fa778b81e26953fe5ab796354f、IsHeckeGaloisIff.lean 560b43ec28ddf829098f7ca0a97a82993789b0ba、EvPowLeExp.lean ccb5d5e973715c911182ec8d36614183ba252415、LengthLeOfSpan.lean cc8a62ca2ae706bcac94cc6e489850bb4fc25bd1；src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs 下 PeriodLinearRelationDensityOfUnfoldingSteps.lean 548f3b26c5b1ff82ee5a8da196beebb62c6a5781、SeeSawPeriodsLinearRelationsDoubleStep.lean b987ce3744712a54b8415b0dd7975accebd1f8ab、TprodEqZeroOfKFinOff.lean f76a94dddfa7c4bc5839d5b223b3fe89b7f1ae33；src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/SobolevFormEqZeroOnSmoothOfKFiniteDiscreteSeries.lean 718ca5a5fce95452f01dd7f9756c3c6892c87bdc。另定位 lenUnit_natCast_le、admissibleMeanCondition_holds、goodPointMultiplicityLeRank_proof 的搜索片段，不计为全文核验。
- 远端回读正文 blob 8e934047d7b3847fb02d39f12bbdb4ca14699637，8编号章，249文件内标签无重复；新增两节环境栈配对、全部新增 ref 在同文件存在。容器本轮实际命令检测 xelatex/latexmk 位于 /usr/bin，无 lean，/mnt/data 无完整工程，git ls-remote 退出128（Could not resolve host: github.com）。443b983 的 PR workflow runs 与 combined status 均为空；不是 push 编译结果。未生成或推送新完整 PDF/log，未修改工作流或定时配置。
- I 保持条件归约；II 本轮未新增独立证明；III/IV 的真实供给未整体闭合，LinkN 回传跨板块推进；V 补足周期密度与共同积分的必要机制。剩余 CutGivesAlt、切除族 ConclF 的实际局部界、MultLe、ItSpans/Std 与真实积分消失，另有 FoldOK、GeoOne/Row0b、VWin 计数、LinkDIVt、最终整除。终端 H 未无条件证明，完整 Lean 重放、第211章反例证明项隔离及整本 XeLaTeX 编译未验收。仅修改原文件，不扩大旁支。


### v0.208 — CutGivesAlt 精确分母、乘数秩及 MainX 双重商积分（2026-11-25）

基线 [baa3e43](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/baa3e43b0f8925257b067c4efa6a74ccc008ebe8)。仅原地修改第701–708章正文与本台账，新增文件0、编号章0。正文实际提交 [056204d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/056204d806e7a533526b8b10b583be04c8cf757e)、[6149ccc](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6149cccf7f417f133f0f2a37e73abf6851d44968)，新增6个显式命题/定理，远端回读新增正文8566字符。

- III/IV/V：prop:linkn-central-denominator-708 引用有限群复表示半单性与中心本原幂等元公式，N=|G| 乘中心幂等元的系数在 Z[ζ_N]；真实 O 的分式域含本原单位根、O 整闭，故整提升存在，嵌入单射给中心性下降。实际 G0g 阶由 restN_card_levelGroup_eq、card_PlG 给 restRowsFiniteGroupCard，Pend.zetaPrimitiveRoot 给根；每个完整标签的 atPlace(eSer) 乘积为中心幂等元，一次乘 N 得 z_p，goodVec 上有限求和得 mapCoef(z)=N e0，不误乘 N 的素位次数。真实 Q.zO/Q.zO_comm/hEig 仍是整作用的必要识别。
- prop:linkn-good-cut-witness-708：S_i 由 ptV 对应 typeV 中存在 e0F≠0 定义，keep(i) 等价 Zgood 非空；pt_surj、typeV_ne 与 eigenAction 给 Zgood⊂S，S∩Z⊂Zgood；取同一 z 的 Q.zO，hEig 给 good 谱上 N I、S 外零。Nc 字段由非零 goodVec 乘积选同一 goodTuple，各交换局部因子均不消去 F，再选各 eSer 的非零本原幂等元，tuple_labels/nc_of_type 供给 Nc；同点的不同 PI 用 Conclusion41 的参数排列及实际 isBCV_of_perm 运输。真实 hDZ、局部禁根/平方自由性、eigenAction 及类型供给仍待验收。CFacts.exists_good_cut_facts_tie4 实际使用同一个 c：pre_cut_alt、cutRec_cut、facts_of_galois_preconditions_of_cutRec（Cheb、LocalFiniteness、LocalTateDuality、LocalEulerChar、残余秩及权重跳跃等）和 compatibilityTies_eigenRestriction 给 NormChoiceFacts、Tie4；保留 nchCut/nchTr 的定义识别，不宣布 CutGivesAlt 已无条件成立。
- prop:linkn-mult-rank-708：合法 j,w 的 locs 上 R_i=goodRows，ConclusionZ 给各 multiplicity 和≤dM，IsotInternal 给等型直和维数，LocalisationUniqueness 在同一 j,w 与 TwLoc 下给 R_i 两两不交，双和化并集单和≤dim M_j。非空 locs 固定 i0，Conclusion42 给 thetaP thetaT 在各块上非零标量，直和性给 thetaT 单射，mu_w 及像秩识别得 zeroSpaceRankAtPlace，再用 adm3 得 dZ0。空 locs 时直接零。对应 multLe_of_rank、theta_injective_of_scalars，接前轮 linkn-cut-budget，不从普通维数自动推出真实 ConclusionZ/42。
- V：prop:mainx-cell-weight-708 对闭 R、紧开 K，H_q=R∩qKq^-1 紧开且含1，rho(H_q) 正有限。见证 1_{qK}/rho(H_q) 的 R 轨道积分在 RqK 上为1，外部为0；rho 逆不变给右不变，实际轨道集 H_q r_0^-1，G 上积分为 mu(K)/rho(H_q)。有限双陪集去重，T'、w 先于函数固定。prop:mainx-commuting-product-708 在实际交换乘积同构及 R 分解下，由 Haar 唯一性选 A、R_A 测度使给定乘积归一化成立；逆不变由正有限测度矩形消去因子。非负 Tonelli 给乘积 coset cutoff，IsQuotIntL1.cutoff 给绝对可积后才 Fubini，有限位内积分全零推出全局零。对应 CellInt.quotInt_finiteCells 与 CommProd.quot_vanish_of_prod，保留真实 cutoff 存在性和测度公式。
- thm:mainx-iterated-finite-vanish-708：内层见证唯一性把右 K 不变及零支撑传到 F1；C 紧由有限 sK 覆盖，R、G 逐因子分解给有限双陪集支撑。先固定 T'、w，再对 F1(a·) 及所有有限位 Iter2 中间函数 g_{a,a'} 应用同一有限胞腔公式。H_a=Σ w(q)F2(aq,·) 的全局内积分为 Z(a)=Σw(q)F1(aq)。有限位 Iter2 外层零及权重统一给 H_a 的有限位内积分全零；对 G2 再 G1 调用交换乘积判据，得 z=0。对应 VanCore.vanish，不在未证绝对收敛下交换两层积分。真实 jac/bes 分解、Haar/cutoff、DoubleStep 识别及局部 Iter2 零关系仍需验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读9个不同源文件的全文或关键段：src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsGood.lean e24990427b5a0ca60f66ceda1f61379ad17b65ab、CFacts.lean 7047b008cb0ce50e0570c4e86d4080e57ef5aa6b；src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/HeckeGaloisCriteria/ExistsUnitOneAddGenerator.lean 24be603bb5d8d63d9d2dffdf5dd60f4e3d000d40；src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CentralElementsFromIdempotentCoeffs.lean 9ef7e3d8471787d0d5dd4f9412d17eee3c99dbeb、GoodPointMultiplicityLeRankProof.lean 93babe0522d413649fdcee97d92a57225c944ed2；src/Formalism/SharpRestriction/AdmissibleParameterJoins/NandDIVb.lean 94ba22355c9d9325823577e18fb4f245670961ac；src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/QuotientIntegralVanishOfIteratedFiniteIntegrals.lean dc17ed4d4ded3c0e5f55c549aecb67acb2884dbd、QuotientIntegralFinitelyManyCellsWeightedSum.lean 13b4d07f2cc855531d9ff73eae4c9f28a062dfe3、QuotientIntegralVanishOfCommutingProduct.lean 160d82aa1adde5a1c385f452c3d7606b175de89d。
- 远端实际回读正文 blob cbe264c23e19ccecf2b220b101f8759b9b59f8dc：8编号章、257文件内标签无重复、两新增节环境栈配对、全部新增 ref 在同文件存在。本轮实际容器命令检查 xelatex/latexmk 在 /usr/bin、无 lean、/mnt/data 无工程；git ls-remote 退出128（Could not resolve host: github.com）。6149ccc 的 PR workflow runs 与 combined status 为空，不代表 push 编译成功。未生成或推送完整 PDF/log，未修改工作流或定时配置。
- I 仍条件归约；II 本轮未新增证明；III/IV/V 取得真实 CutD 分母、乘数秩和商积分消失的条件推导。剩余 GeoOne/Row0b、VWin 计数、FoldOK、切除族实际局部界、LinkDIVt、ItSpans/Std/DoubleStep 与最终整除。终端 H 未无条件证明，完整 Lean 独立重放、第211章证明项隔离、整本 XeLaTeX 编译均未验收。不增加旁支文件。


### v0.209 — WordFacts 坐标度量与 DivClausesR 四项条件（2026-11-25）

基线 [e821a78](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e821a7831ff707298e98ea424850cd7c0399eb63)。原地修改第701–708章正文与本台账，新增文件0、编号章0。正文提交 [5ddc3c1](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5ddc3c162550bcb54132d6d80f99dacb630fb31f)、[9ea0e77](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9ea0e773b98750f3403c6e5b08e9cdc36867e7ef)，排版修正 [26d09b6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/26d09b6941f09bba5182255b97fbcc410d3b6ce3)、[b523190](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b523190b40dc69d9968e207ca138148060f01070)。新增8个显式命题/定理，回读新增正文9169字符。

- V：prop:linkdiv-coordinate-dual-708 对 eN、eR 的线性同构和实际格等式，配对 Bk(eN x)(eR y)=B(x)(y) 将 B(Nc)⊂Rc^vee 运输至 Bk(LN)⊂LR^vee，零映射双向等价。对应 oneMap_of_coord、ne_zero_of_coord。真实格为 shiftLat，保留 hNu.lat/hNs。thm:linkdiv-frame-norm-708 在同一无限位按 fcoord=X^-1 z，U_N=X_N^-1 P_N X_c、U_R=X_R^-1 P_R X_E 由 Gram 等式为酉矩阵。双线性配对矩阵 M_c=P_R^T M P_N，故 X_E^T M_c X_c=U_R^T(X_R^T M X_N)U_N，转置酉矩阵仍酉，算子范数不变。dualFrame 用逆转置而非逆共轭转置；非零配对经嵌入及可逆框架保持非零。对应 RBTieOp.opNormAt_tie/htMap_tie、RecBridge.opNormAt_pos_of。真实 frame_unit_of_tie 的前件须先识别，不能循环引用。
- prop:linkdiv-dual-slope-708 以 Ψ(f)=f∘eR^-1 给整对偶同构，原对偶坐标 P_R^-T a，实际对偶框架范数坐标 X_R^T P_R^-T a=(U_R^-1)^T X_E^T a。逐位范数等式给整体 realize 范数，等距加法双射保持秩、离散性及离散格余体积，非离散用源总化分支。对应 RBTieMu.muDual_tie、RBTieSlope.slope_eq_of_norm_eq。prop:linkdiv-word-height-708：B≠0 时各位范数正，log 单调性与同一正平均给 htMap≤hu−k；全虚域按每无限位两个共轭嵌入分组给 meanEmb_eq_meanLog，保留 hTie_of 的 hk/hnum/hh。三项 WordFacts 使用同一 Pk 的 DivClausesR 前三字段、hNu/hRR、tH、tFo 与 rhs_le_record，不以 DivInputs0R 代替包含 val2 的 DivInputsR。既有 LinkDIVt 十字段和终端窗口归约直接复用。
- prop:linkdiv-shift-pairing-708：局部 N'_w=π_w^-τ N_w，整数赋值≥σ 蕴含≥ceil σ≥τ，局部化仅除单位，平移后取整值。真实 val2 固定 F，l1b 给 Pt=ζ B(φ)(ι Pq F) 且 ζ 局部单位，RR_spec 识别局部格，遍历所有 w 给全局整对偶。对应 DivIntoDualShift、shift_pairing_formula、divisor_into_dual_shift、IndefColsR.intoDual；真实 RR_spec/latticeGlue/val2 仍须验收。prop:linkdiv-shift-slope-708：局部自由格的 idx=-dτ，lcv 差为2Σlw idx，真实 muDef=-lcv/d（d>0、同一全虚域及框架），故 muDef(N')=muDef(N)+2Σlw τ。对应 shift_slope_mu、mu_log_conductor。真实 shiftEx、Nu_lat、sg_fin、Xc_unit、a_pos 为必要前件，给 DivClausesR 第四项。
- prop:linkdiv-exact-log-average-708：非空有限 V，若 x_v≥0、x_v=0 或 log(x_v²)≤a_v，平均 a≤t，则 c_v=exp(a_v+t−平均a) 给严格正上界且平均 log c=t；零配对单列。对应 exists_cu。height_chain_atR 实际按 lf 的纤维求和，保留 κ 与 min_p Σlogλ，CBData/nKcb、complex_height_cast_at、Pq 满射、商框架及 log_eigenvalue_sum_le_min 供给逐位和平均界，HtNums.le_hu/eig6 给目标平均。真实度量、特征值供给尚待验收。
- prop:linkdiv-passage-loss-708：δ≥0,Q≥1,3δQ≤1，μ0+hh+28La≤Q，La≤λ0，λ0≥0、m≥1、C0≥28，得 δ≤1/3，Lpass=3δ(μ0+hh+28La)+28La≤1+C0mλ0；不要求括号非负。真实 P.extra.passage/level、boundsMu、Qb、L3main、errB 给 μC≤μ0+Lpass、μ0≤T+2Fo+Eb、Eb≤R.errB，四项接 RecNums.divIneq 与 divIneqRecord。保留 NcF=Nc 及 Ch、nV 等记录界，不从目标反推 Qb。真实 DivInputsR、boundBR、passage、val2、divIneqRecord 及 wire4F 仍是必要输入。未将数值接合冒充无条件 LinkDIVt。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，核读15个不同文件全文或关键段。路径相对 src：Formalism/LocalToGlobal/Divisibility 下 RecBridge.lean 7feeab6e0483aeb44a7b36e75af04f8e8a792d94、RecBridgeTied.lean 008d3f4dffea0a919e19a0606435308eb97ad6c1、RecBridgeSel.lean 2ee9576511e6bec02f0a43067c58dbe473210f82、LinkDIVL2R3Col.lean 763b3d427562930dad6d5195d02bd58e9996d834、ConstantGeTwentyEight.lean a61b39dd907ac9c5a935742838dc57b349ed0bbd、DivisionHeightBoundStatement.lean 9a65905721974e6b41a5c0c4e85e116a297f576c；Formalism/SharpRestriction/Divisibility/HookProducts 下 RBTieOp.lean 932503ee352385cd024d072ea5f12e5715f1ce81、RBTieMu.lean 4db8b327b4d516bc79511139b98743345b6324c9、RBTieSlope.lean e6c3ce801f9712fccbb3fc463f495de0f31c14ac；Formalism/QuotientMetricDivisors/HermitianTwistDivisors/TwistedLatticeNaturality.lean 1c923397e28391df1dafa1a5102c987ad3d64446、Formalism/QuotientMetricDivisors/DivIntoDualShift.lean 4299f720a18dcb1a843692dd30e29f2f36f54d53、Formalism/LocalToGlobal/IndefiniteForms/PairingConditionOfInverseMatrixIdentity.lean 9ebe2cdf066e01db07fdf20fab399dca27b55218；Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1、Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean a6ac464a67f99a546566ee3a3e0fd1db1f4c2550；Development/AbelianVarietyTheory/Counterexamples/DegenerateExamples/NotAdmissibleWithAmbientTop.lean c8455cdf6f25f8c48ad2dec811c895fdbaa1fc02。
- 依赖审计：ZeroFreeAllOfTopG/TopWin 的 ε 在 eD/eL 固定后选择，完整窗口及 FormB 判据已在旧主稿给出，本轮不重复。实际 NotAdmissibleWithAmbientTop 文件含反例也含普通 relabel 引理；上一轮 CentralElementsFromIdempotentCoeffs 导入该文件并不等于使用反例作为证明公理，也不足以确认终端证明项隔离。第211章 SchwartzBruhatConvergence 的证明项可达图仍未取得，不能声称已排除循环依赖或隐含 GRH 假设。仍需固定源 Lean 内核重放及实际 axiom/proof-term 依赖检查。
- 远端回读正文 blob ffd8646e10ca8eabec5d04fdb3e851ade360e1cf：8编号章、267文件内标签无重复；新增两节环境配对、全部新增 ref 在同文件存在。命令检查发现新增斜率算子误写 muDef/muDual/muCC 为未定义控制序列，已两次原地修为 operatorname 排版，并纠正 DivClausesR 总字段数为4（WordFacts 使用前三项）。此为静态质检，不代表编译通过。本轮实际容器检测 xelatex/latexmk 在 /usr/bin，lean 无可执行命令，/mnt/data 无完整工程，git ls-remote 返回128、Could not resolve host: github.com。b523190 的 PR workflow runs/combined status 为空，未取得整本编译证据，未生成或推送新完整 PDF/log。未修改工作流或定时配置。
- I 条件归约保留，II/III/IV 未新增独立数学证明，V 补足 WordFacts 度量识别与 DivClausesR 条件运输。FoldOK、GeoOne/Row0b、VWin 核心计数、实际 DivInputsR、MainX 底层几何、最终整除供给仍待验收。终端 H 未无条件证明。不新增旁支文件。


### v0.210 — NumRecTieH、FTie 与 BridgeRowsF 的精确接合（2026-11-25）

原地修改第701–708章正文及本台账，新增仓库文件0、编号章0。正文提交 [4accfc6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4accfc6a01cd27e59943c1403dc9a38eefe1510b)，回读 blob 0cac231810d3e2619885c02270cbc180fa93ed0d；新增两节、4命题1定理、5994字符（含段间换行）。

- V：prop:linkdiv-fo-support-708 对同一 eJ、D.plEq 两个双射，在 Tw 与 supp 像的并集上补零并两次换元，得到精确 2FoOfR=L.Fo，不需要非负性或两支撑相等。真实 Untwisted、F_supp、FTie、lw_plEq、ramw_plEq 是输入，系数2来自 SizeData₂.sz。
- V：prop:linkdiv-hook-record-708 在真实 aPlusQ_int、非增及末项≥1 下，floor/toNat 不改整数，排序不改行长，直接引用 HookProducts.hookProd_mul_prod 与 Gamma(n+1)=n!，给 logHook_eq 的严格正差因子及阶乘索引。实际 sigPar_succ 分三段交错条件，再经 aPlusQ_eq、aPlusQ_last 得非增及正性；不重复经典钩长证明，不冒称实际权重已由此构造。
- V：prop:linkdiv-height-record-glue-708 保留 NumRecTieH 五项（datum、异质 word、prime、del、eta），hB_eq 与 hX_eq 均按同一 Bool×HH 与 Tau 双射换元；ofRecord_hA、Lp_eq 识别后，hnum_of_numRecTieH 给 hu=SZbP+ΣK−ΣL6，hTie_of 用同一 Z.kapR/κ 共轭平均，取得 hu−meanLogκ=D.div.h(u)。DivisionPackageFace.ofOpen 仍需同一 Pk、坐标同构、格框架、brTied、NprimeDef 与 DivInputs0R，真实 val2 另计。
- V：prop:linkdiv-rhs-record-708 保持 NumRecTie 九项，分别用非负 AaLa 与 m x^eps(B0+Nc) 放大系数，再用 C≥0、Cabs≥1、x>1、eps>0 放大幂次；不假定主项非负，不按字重选 C。对应 rhs_le_record、RBNum.numRecTie_record。
- V：thm:linkdiv-family-threshold-708 按 BridgeRowsF 实际十字段取 C=max(C1,C3,C2,0) 及十二阈值的最大值（含 Rw.1、Fm.x1+1），同一 x,i 选包 P，再对全部字调用 WordFacts，Compl3、degree_weight_bound 的单调性统一 C；其余字段同族供给。linkDIVt_closedF 先 e1、e、K，后 Fm、CH、依族常数、x,i,u；TuSize、DGamSize 和 DIVinN 不混同。该证明是组装逻辑，不证明 BridgeRowsF 十字段的真实存在。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际读取全文或关键段的9个源文件（相对 src/Formalism/LocalToGlobal/Divisibility）：RecBridgeWire.lean 40a1898be51c995e30b150e9e8c66df60e8ddd8a、RecBridgeNum.lean 91927d490072730d635d0a43e435ef40aec7590f、RecBridgeMkF.lean bfcc5b2f50a872f772787639e7ddcc19ed383db2、LinkDIVL2R3Rec.lean f164dae187dcbafb9a940fd04f14b849f7cea7d5、Inputs.lean fd0d6f048853606c2bf71bb3f949166e7da9ff6e、RecBridgeSel.lean 2ee9576511e6bec02f0a43067c58dbe473210f82、RecBridge.lean 7feeab6e0483aeb44a7b36e75af04f8e8a792d94、DivisibilityConstruction/RBNum.lean 2149e2fdcabb1bd74de5d8331d9330498da089ef、SmallTies.lean e187d0412e4eef80370b6bbef45356aa63647d08。钩长公式采用固定源码声明定位，本轮未另行查证纸本文献定理号。
- 质检：远端回读8个编号章，274个文件内标签（无重复）；新增两节环境栈配对，新增3处 ref 全部存在。实际按提交查询 push Actions 得 [45571810610](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/45571810610)，completed/failure，build job 139060025702 的 steps=null、logs_url=null；日志下载返回404 BlobNotFound。不能确定失败是 TeX 源码、字体还是运行环境问题。combined status 空不是成功。未获得整本 PDF/log，不声称实际编译通过，未提交未经验证的编译产物，未修改工作流或定时配置。
- I 仍条件归约；II、III、IV 本轮保留已有成果，没有新增独立数学证明；V 细化数值及族级接口。真实 FoldOK、GeoOne/Row0b、VWin 核心计数、MainX 几何输入、DivInputsR/val2、BridgeRowsF 真实供给及最终整除仍未无条件闭合。完整 Lean 重放、第211章反例证明项隔离与独立专家复核仍未完成。终端 H 未无条件证明。继续冻结旁支，不另建文件。


### v0.211 — DivInputsR.val2 的切除、整格赋值与分式理想消去（2026-11-25）

基线 `7eca86eeec52c74d6306b9da9ed9e08146c0d5f8`。仅原地修改第701–708章及本台账，新增仓库文件0、编号章0。固定源 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。沿 DivisionPackageFace.wordFacts → DivInputsR.val2 → ServJointF.val2AllAtRF → perToVal2F 实际调用回溯，不增加无回链旁支。

- prop:val2-shift-cancel-708：用非零分式理想的可逆性，消去同一 I_u，从 e(N_C)=I_u L_0、N_C=I_u N 得 e(N)=L_0。有限支撑、plEq 双射、sgFl 两次取整、I_u 非零及真实 NprimeDef、hNu.lat、shift 三项识别逐一保留。
- prop:val2-stable-cut-708：对 StabLL 的实际稳定分支，有限整系数和属于 carrier，取单点 S={x} 即 CutUp。FormAt 分支需实际 OForm、整数嵌入和水平算子，不作无条件断言。
- thm:val2-cut-span-708：固定测试 F、实际切除族 S 与整系数 c_y，利用 perCol_lin 与 dcPt、嵌入单射把配对写成有限整系数和。局部赋值下界集合是 O 子模；生成元界经线性映射原像闭合传至整个格。保留零值和负阈值，按 mu 与 plEq 选择同一素位、同一元组、同一整数阈值；adm2、ColBrF.Tied、CutUp、nu_into 为真实前件。结合旧 DivClausesR/WordFacts 而非重复经典代数。
- 实际核读固定源（路径相对 src）：Formalism/LocalToGlobal/GroupLattices/ServJointF.lean 8528595b43c92b8a7d3a8a1409a3e3f0849a2b88；同目录 JointServices/ValIntNonneg.lean 574985b9c44b6b19d300960278a0247456939e8d、Cut.lean 660e85660c20ee4b88d9c3b4903b0664f33f1473、ShiftIdealSgFl.lean 549695d761165ada4c9bac2ad87a8869fcf88d10、PerTuple.lean c4e3bc53e590280d1acb8121c2f523eaec9e5788；RecBridge 中 wordFacts 的调用由固定源搜索片段确认。
- 写入前静态检查：原章节数 8，文件内标签 278 个无重复；新增环境栈配对、新增 5 处 ref 均在本文件定义。新增正文 3867 字符。此为静态检查，不能当成整本 XeLaTeX 编译或 Lean 内核重放。未生成或提交未经验收的 PDF/log。
- I 条件归约保持，II–IV 未新增独立证明；V 补实 val2 条件传递，不宣称实际 CutUp、adm2、格与周期记录供给无条件闭合。终端 H 未无条件证明，完整依赖审计、第211章反例隔离、独立复核和整本编译仍待验收。


### v0.212 — 实际 hMt 供给、正定复化及族级稳定切除（2026-11-25）

基线 `2782a146acf3fdc51324d322d2c9e57fa546eb2e`。原地修改第701–708章和本台账，新增文件0、编号章0。优先纠正 v0.211 的下一步切口：实际 TopShape.shape_closed_link_n_of_green 的 hBR 调用 cut_of_stable(hMt Fm (d3_a hc))，而非 cut_of_otie；OTie/OForm 的平坦基变换分支冻结，不能因同名 CutUp 视为终端必要义务。

- prop:mt-carrier-equality-708：数域整数环有限自由于 Z，有限生成全格取整数生成集 B，单射半线性 j 的 G=j(B) 同时实现 O 系数 carrier 与 O_K 系数张成恰等于 j(N)，保持实际系数嵌入 o(O)⊂O_K，不凭空扩大原格；保留 D.O_int、全格及复张成。
- prop:mt-complex-forms-708：直接引用经典正定 Hermitian 谱定理，固定 S* S=σ(H) 及 j、ρ，保持度量、作用、乘法、幂等自伴投影与同一整格。prop:mt-center-extension-708 直接用经典群代数共轭类和中心基，代替源共轭平均后除群阶的展开，仅要求 u 在中心乘法相容，给 Tie1.cen。
- 真实调用：PkRead.exists_pkT 在 mA/mL.Laws、D.O_int、starLL_cx 下分别选择 sA/tA 与 sL/tL；同一 tA/tL 参与 levelChain/liftSpaces、参考元组商行基；ReadPk.Mtilde=sA.lat，read_of_moved 的 stable、stable0 取 true/false tA 并按实际类型等式运输。stepW_core 从 l.what₂.r.Y.stable 给 Core.mtStable，recAtG_of_two_passes 取第二阶段 c'.mtStable，hY 对同一 Y 识别 nch/xd。真实几何记录和 Laws 供给仍待核验，不能用另造 satRec 替代真实对象。
- prop:mt-family-transport-708：QD 的第三项给 MtStableF，取 Fm.x1+1 满足严格成员前提，接原 CutUp 稳定分支。classSel → sevenDuties_of_class → familyClass_sevenDuties_and_stableLattices，nonempty_hyps_of_allRows_alt 取 hD 第二项给 hMt。classSel 固定同一 cls/pick，memberTop_final_contextParameters 经质量体积、两阶段构造、goodScaleContexts 保留 ε 最小值、sup 和各尺度阈值；qd_setDiv 保持 what₂ 稳定，真实新素数、族存在性和非空设计仍须验收。
- 实际核读固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 的文件全文或关键段（相对 src）：Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries 下 TopShape.lean 3f791ca182db235c4a8ff582d3f038019320d5cd、NonemptyHypsOfAllRows.lean 6a09205dfc3e57486ecbc27517072f3c27f09a51；Development/AutomorphicArithmetic/CharacterBoxes/ClassSel.lean bb17cd650ebccefed17812bdc2c16cf7d4c3d8b1；Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition 下 ExistsFormsTieOLatTie.lean 3793f27f9fbd6e4a8dba51e28cd597553c31ec61、ExistsComplexificationOfDefiniteGroupForms.lean dd21d09986c93b2d44504c755054fefffb18c1e7、ExistsRowLiftReadingDefiniteFormCoordinates.lean f92ea27fb80f1ec1048dbbd9f3045c82a4a6ed35、ExistsReadingInMovedRowData.lean 59891373fab33415a27a80ec4fa1738f6e308547、ExistsConstructedCoreOfAllConstructionStages.lean 2a5779193d25d8d5e261088445c90c5ee1dd29c5、MemberTopFinalContextParameters.lean 57bbacbaa90ede7ca71597de15b9a3e17cc9786a、LayeredAutomorphicDataExistsOfTwoPasses.lean f806b0837feaff12732319d3363e4e69eb1145a8、ExistsLayeredDataOfGoodScaleContexts.lean 602831e3781a09ebc44c278956ab2ed88ced7d69；Development/AbelianVarietyTheory/Definitions/GlobalTwisting/FamilyClassSevenDutiesAndStableLattices.lean d374790f09344ec85412f3134f3b8bb47256dce8；Formalism/LocalToGlobal/IndefiniteRealisationChoice.lean 87d43565f202563cbaad459b69a9d2d71b53ca92。其余 ReadPk、sevenDuties_of_class 由搜索片段定位，不计为全文核验。
- 本次写入前静态检查：原编号章 8，文件内标签 283 个无重复，新增环境栈配对，新增 5 处引用均有定义，新增正文 5762 字符。容器实测 xelatex、latexmk 在 /usr/bin，无 lean，/mnt/data 无完整工程，git ls-remote 退出128（Could not resolve host: github.com）。上一提交 2782a14 的两个 push Actions 45572578441、45572578585 均失败，日志 404 BlobNotFound；本轮未生成未验收的 PDF/log，未修改工作流。经典定理采用标准名称及源声明定位，不声称重新核对纸本文献页码。
- I 条件归约保留，II–IV 未新增独立证明；V 补实真正使用的稳定格/复化切口及族级运输。真实 Mat1.Laws、moved 识别、adm2 周期估计、FoldOK、GeoOne/Row0b、VWin、MainX 几何输入及最终整除仍待验收。终端 H 未无条件证明，Lean 全传递证明项及第211章反例隔离、独立专家复核、整本编译尚未完成。冻结旁支。


### v0.213 — 真实层矩阵律、局部赋值及 adm2 三类素位（2026-11-25）

基线 `3b4cc4b2c69f24fa7891f9bfa7495ef2db4acaec`。原地修改第701–708章和本台账，新增文件0、编号章0。沿真实 rowPk_nonempty → mats_laws → lvlMat_laws 与 TopShape.hA2 → closed_family_admissible_twist_link_alt → admissible_family_of_inclusion → famU → admissible_level_two 的第一投影反查，不投入 OTie 旁支。

- prop:level-compress-laws-708：同一投影 J,P,Q 保证压缩度量正定、截取格有限生成与满秩、中心作用乘法及自伴幂等。直接用数域整数环 Noetherian 性、清分母、标准投影代数；保留真实 CSD.Good/posH、ActGood/ActRat 和 IsAbsIrrChar，零维分支单列。mAU 的两层、mLU 的逆字符及越界零矩阵、ixOf 的真实元组识别、rowPk 同一见证逐项接回上一轮复化。未证明真实 CSD 与特征标输入。
- prop:adm2-local-span-708：用局部赋值环而非仅全局整数环张成；半线性数域见证经有限和传递，保留 base/twisted 的 UsedT、非参考元组及 Qp 排除条件。prop:adm2-multiply-unit-708：列标量与局部周期相乘，损失恰为同一 vDG；生成素位局部单位消去保持赋值与实际配对等式，零值分别处理。
- admissible_level_two 第一投影三分支：p=T 先用 NuAtTDef、p10、互素稳定子消掉 vDG；p≠T 且 p∈{g0,g1} 由 atG 核心界、SgAtG、NuInM 消去单位并以 sg_atG 识别；其余素位按 VV 空/非空取局部服务成员，gain/ErrDefs 逐项抵消周期损失。最后只用 floor≤原值；不混入 adm12 第二投影。famU 九个阈值及 3^(5/ez) 合并，Closed 八条件同步正 ε 与尺度字段，C1 不能逐素位重选。实际 pt0、ptTw、per0、perTw、p10、atG、serv 的供给仍待核验，不将周期界冒充经典定理。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 实际核读（相对 src）：Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition 下 NonemptyRowLiftFamilyOverColumnChoices.lean e77bba8418ea8876608bcbb8ad3ca7e5b4548669、DefiniteFormsAllTuplesCoordinateLaws.lean 6cfe1bd8bcfe68ddf7a679577812c4ec09d859be、FormsCoordinatesIndexOfFamilyTupleEq.lean a193f71d7073068f12e8fb6af688433e82176970；Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ClosedFamilyAdmissibleTwistLink.lean 97abe4b3143412e37093bf44a83f616c641a0759；Formalism/LocalToGlobal/GroupLattices/AdmissibleAtGeneratorPlaces.lean bbb2823b45cc69a4c648c8b009459c2f83caa014；Formalism/SharpRestriction/Divisibility 下 WeightDegreeSizes.lean aa98a1fc03fe14d107d8aa05ea0fd94a5580dab9、LocalQuadraticParts.lean c89c0cac1fccf0ac28b4129f1d8f1ca5b689a265；Formalism/QuotientMetricDivisors/HermitianTwistDivisors/AuxStatement14.lean fdc2cbfe5a3c70b157397f268cda67ada63fbc29。level_operator_spec、GServT 通过搜索片段定位。
- 质检：原编号章 8，文件内标签 287 个无重复，新增环境栈配对，新增 3 处 ref 均有定义，新增正文 6535 字符。核读既有两个编译工作流；仓库工程目录无已提交 PDF/log。容器实测有 xelatex、latexmk，无 lean，无完整工程，git ls-remote 退出128（Could not resolve host: github.com）。上一版两个 Actions 45573259220、45573259195 失败，日志404；不能据此定位 TeX 报错或环境故障，未修改工作流，未提交未验收 PDF。经典定理仅按标准名称及固定源码定位，本轮未复核纸本文献定理号。
- I 条件归约保留，II–IV 未新增独立证明；V 补实矩阵律和 adm2 的条件式组合。实际 CSD/周期/服务/计数与几何供给、FoldOK、GeoOne/Row0b、VWin、MainX、终端整除、完整 Lean 内核依赖、第211章反例隔离、专家独立复核和整本编译仍未验收。H 未无条件证明。


### v0.214 — 共用 RowInt、逐类整数配对与稳定子共同分母（2026-11-25）

基线 `48a53f5fa2b4dcc14e1f8f6bf08bc48d3bc63ecb`。原地修改第701–708章及本台账，新增仓库文件0、编号章0。沿 TopShape.hA2 → aPer0/aPerTw → six_rows_at_member_alt → OverCols → ColView.rowInt 实际回链合并两支，不再重复周期分母估计。

- prop:period-row-lattice-read-708：对真实生成集 G 用 OtoLL(c_v) 的整性合成 y，latT 成员等价给原坐标整格；per.crd 与 isFormOf_mem_iff 送回同一有理行 x。rowInt_of_sameForm 分别用 per.ref、per.tw，RowIntModel.mtildeL_rep_mem 从同一类代表读出 nabAt 及 rd 的系数嵌入。不得另取饱和格、用 false 层替代 true 层或改变真实元组。
- prop:period-class-integral-708：实际 delAtr/nabAt 双格配对整数性、polOf_evV、map_pairB、pairBK_apply、PerIn.wt=1/n_c 共同给乘稳定子阶的逐类整数配对；保留 extNormB 归一化、lsh_lat 与 famP.Ok。实际 pairBDual → pairBDualK → TransDual.nabDelDual 与 TauLat.tauLatLattice 尚需审计，不由普通内积推断整性。
- prop:period-common-denominator-708：同一个 y=Σ b_c/n_c 先于全部素位选定，n_c|DGam 给 v_w(n_c)≤e_w v_p(DGam)，非阿基米德有限和不产生类数因子。全局整数分子时才有 DGam*y∈O_K；扭曲保留 p∉Y.Qp(μ)，经 DGamDef.one 识别同一参考 DGam，参考与扭曲的 Lagrange/注入条件分别保留。pcTw 的格外单类总定义、空类集零空间、格内 ptEmb∈ptC 和 UsedT 非参考消去逐项明确，不推断格外整数性。
- 实际回链：rowInt_over → ExistsRowsT.rowInt → colView_of_built；row_aPer0_of_overCols 取 C/hC 与 perDec0At_std，row_aPerTw_of_overCols 取 cv.tup、tw_eq、标准 C/t/ht、perDecTwT_of_std 与 perDecTw_of_at。six 第三/第四投影送 AllRowsAlt.aPer0/aPerTw，接上一轮 adm2。两周期共享原始构造的事实已确认，但不等于无条件获得真实 OverCols、双格/列匹配或族存在性。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation）：PeriodAdmissibleOfIntegralPeriodRows.lean 971a7fbf29d7e0461c2f6348befc28f12ce6da1e、AdmissiblePeriodTwistOfIntegralRows.lean f80b214383e651d2dc9cac46b786cab623f878da、AdmissiblePeriodTwistsReductionPlaceTuples.lean c8b5e23e642f190f5cdd5324b8e497ddfd850bd4、TwistedPeriodsIntegralAtBundlePoints.lean a53db6353abcaa48841b57c9d2cc432cc7cfbd15、AdmissiblePeriodZeroOfClassPeriodDecompositionAl.lean b16b207b4a6ff5a3fbc7c00704528471293c7ae6、VAddNonnegOfInt.lean a97d8e41ac2b07e1bd0dac9b73af1bccfb996abc、PerDecTwTOfStd.lean 94b67c8929f3d77b10386ce3aa99638f60317ff4、TwistedPeriodDecompositionOfClasswiseTwistedPair.lean 9ee9a15f27c1133641ce67054d29009d629887ff、PeriodRowLatticesIntegralProvisionalRows.lean d3df92b5e12286ce0a1a585202638f66c8536fca、ClassPairingIntegralFormRowIsIntegral.lean daf39db837cdeec14df16670d9f228c7f480746b、ColViewOfBuilt.lean f839e433c4d7e1290302a2c7608c3e6bcfe381d4、IsClassSumPairingFormsLat.lean ea23c0914beca43d0fd02d5a96840fe49f87ceee、IsClassSumPairingOfIsFormsOf.lean 2171cb04c1784e562468596c64b02599881e889f、ReferencePeriodIntegralBundlePointsOfOverColumns.lean 822d41cedcc07491941aeba701a9fa55888d23b0；另 Formalism/SharpRestriction/Divisibility/HookProducts/AdmPerTw.lean ec0ab9c05da659056f6b3b2f70cfa4673484de85；Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries 下 LinkROfIsLinked.lean 66e5fddcb389f78669cef5787ef2c648d537bf4d、SixRowsAtMember.lean 9ba4752917966f88bb7b25790782bdd190e2f4a1。声明包装层与搜索定位不计为独立证明。
- 质检：原编号章 8，文件内标签 291 个无重复，新增环境栈配对，新增 5 处 ref 均有定义，新增正文 5993 字符。经典赋值限制、Lagrange、谱定理直接引用；尚未独立核对纸本文献定理号。实际容器 xelatex/latexmk 可用、Lean 不可用、/mnt/data 无完整工程，git ls-remote 退出128（Could not resolve host: github.com）。上一版 Actions 45573791217、45573791216 均失败，日志404 BlobNotFound；未定位失败根因、未提交未验收 PDF/log、未修改工作流。
- I 条件归约保持，II–IV 未新增独立证明；V 合并两条周期估计的必要供给，仍须追踪真实双格、CSD/列/服务、GeoOne/Row0b、VWin、MainX、FoldOK 和最终整除。第211章反例隔离、完整 Lean 内核依赖、专家独立复核及整本编译未验收。H 未无条件证明。


### v0.215 — 标准 Weyl 双格及共轭素位运输（2026-11-25）

基线 ce46965013bf9a54bf9db6bddee46d8b95c2c44e。原地修改第701–708章及本台账，新增仓库文件0、编号章0。沿实际 pairBDual → pairBDualK → TransDual.nabDelDual / TauLat.tauLatLattice 回链。四项代数命题加实际源对应，冻结无关旁支。

- prop:weyl-extend-projective-708：Dedekind 有限投射格的有限对偶族，Σx_i φ_i^t=I，扩张整数环后仍为单位分解，双线性对偶与标量扩张交换；不假设原格全局自由。Hermitian 情形保留对合与 Gram。
- prop:weyl-standard-normalized-708：真实 Fock 归一化 N0、Gram Q、d_j=N0Σ_i(Q^-1)_ij b_i，标准基配对除以 N0 后为 δ，张量积保留各因子归一化乘积。追踪 nablaEqDualWeylOf 的词伴随、最高权求值、下三角系数读取及良基消首项；反向使用满格双对偶。保留 CoeffWord、FockAdj、FockHighestWeight、leadInterlaced、sSYTExists 等实际组合输入，不以标准对偶基存在替代 Weyl 整格识别。
- prop:weyl-conjugate-local-dual-708：第一变量共轭线性故在共轭素位局部化，有限生成元共同清分母、全局成员局部判据；真实 B'=(bar B^t G)^-1。prop:weyl-finite-local-patch-708：有限坏位分别选不在固定素位的清分母因子，有限乘积建立运输格的局部化等式。真实 NabIndep/DelIndep 分别保留整数矩阵代换与 Weyl 局部环可逆作用、detShift，及共同系数空间 VV。pairTransport、pairP_trivial、pairingBSymm 的源接口保留；组合恒等式及内核重放仍待核验。
- 逻辑修正：overCols_goodE 由 overCols_built 和 GoodE 内含的 Built 见证 g.1.choose 给列视图，OverCols.and_left 传到合取；OverCols 是全称蕴涵，不是良好构造存在性。将 v0.214 的 OverCols 存在开放项收窄到实际 GoodE/Built 存在、标准列及扭曲链匹配，不能借空类取得构造。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AbelianVarietyTheory/Proofs/FoundationProofs）：TransportedWeylLatticeHermitianDuality.lean 5aa883e1187f6257ed993704b2062a1a37a5dee8、LatticeExtensionAlongFieldEmbeddingDuals.lean e9ea121654ca94181dcbb844604019d057ff372c、StandardWeylLatticesFockDual.lean 0f27df39c2689dcb1717b5a4e8d5db855f4b4afc、TransportedLatticeLocalizationFreeLeCoefficientS.lean 26a209df6d96eed09b512aa17c1a90a595ba1d68、StdWeylLatticesFgAndSpanCoeffSpace.lean c9c82f6cdb2f42b61fcd6af16267ebe191a204f4、ApplyWordMemDualWeyl.lean 4a06ee09154a62380f3f4657672b43bb7404ff8f、NabIndepAndDelIndepLocalConditions.lean abeecbe46b2d9a6549b17e063b30e2d075004c8f、LowerTriIntegral.lean 3e3f5c0a8f1c81b2d40260fcad11fbac91886b1a、ActPMemLocPNabStdOfIsBasisAt.lean 3349fdd788c646dfe4c8191f1fce7a631562a1f4、ActPMemLocPDelStdOfIsBasisAt.lean 9934882729301523a31ff8f9bbc81916b8060bf2；另 GlobalInterpolation/GoodTwistCoresOverTrueColumns.lean e106cc0ae4ec4a29cab1fdce96b41155e4d52221。
- 质检：原编号章 8，文件内标签 296 个无重复，新增环境栈配对，新增 7 处 ref 均有定义，新增正文 6145 字符。直接使用 Dedekind 模投射性、局部自由性、双对偶与素理想互素性；未独立核对纸本文献定理号。上一版 Actions 45575136859、45575136838 均失败，日志404 BlobNotFound；既有容器无法完整拉取工程，未定位失败根因、未提交未验收 PDF/log、未修改工作流。
- I 条件归约保持，II–IV 未新增独立证明；V 细化双格实际供给并消除 OverCols 的逻辑误分类。剩余实际词/配对组合恒等式、GoodE/Built、CSD、标准列/服务、GeoOne/Row0b、VWin、MainX、FoldOK、最终整除及第211章反例隔离、完整 Lean 内核依赖、专家独立复核与全文编译。H 未无条件证明。


### v0.216 — RecTExists 实际尖点供给与非 Good 补全分离（2026-11-25）

基线 8c4f6c6cf8acf5c84b1e790f69cd641380c8f4f9。原地修改第541–548章及本台账，新增文件0、编号章0。本轮转向 III 主干，已有 prop:rect-segment-extension-548、prop:rect-asym-inj-548、prop:rect-wild-depth-548 不重复证明。
- prop:rect-tame-orbit-548：给定真实剩余满射 R、正则角色 θ、惯性 Frobenius 相容、野惯性平凡，循环矩阵构造 n 维不可约 WD，N=0，Frobenius 行列式 c，惯性特征多项式及唯一性。parEx 的真实 typeEx、extEx、resEx、nameLaws、resBase、nameCentral、resIndep 等供给保留；parUniq 反向依赖 detByType。不假定任意 R 已存在。
- prop:rect-twist-glue-548：GoodMap.Rel 的两个扭曲分解用相对角色 χ/χ'、twTame、parTw、parUniq 相容；rank1 分支通过 Artin 归一交集。反向单射需 tameArt 与 parUniq，不用全局单射作为前件。epsilon 仅在 Rel 有见证时有效。
- prop:rect-wild-separation-548：加法剩余满射 π、Frobenius 阶 n、野惯性关系给不同惯性角色轨道在某野元素上不等；若相等则 ξ(ΦtΦ^-1)=ξ(t)^q，迭代 n 次及 ξ(t)^(q^n)=1 导致 ξ=1 矛盾。循环构造的 J 行列式模1，不能为驯分歧参数的任何一维扭曲。junkData 实际选数域不分歧扩张、同一 Frobenius、Artin、剩余对数的加法满射与开核；真实局部供给未独立证明。
- prop:rect-cusp-slope-fill-548：中心角色模指数 β 除秩 d 得 e，实模扭曲 e(xν^s)=e(x)+s，非 Good 尖点以 J_d⊗|.|^e 补全，满足 absCentral，且在需要的 Q_g 分支与 Good 不相撞。LawsT inj 仅右侧 Good；twist/central/dual/depth 有实际前件，不能误称完整 LLC。artEx 的唯一性投影不被 recTExists 使用，实际 Artin 存在及归一化仍须复核。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读：Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/RecTExists.lean b578601dc02600072c535ff22501a7295f35954b；Development/AutomorphicArithmetic/Foundations/LocalLanglands 下 RecTTransport.lean 631f12febe08029e0d1d11139a704a6aaab367fb、Multi.lean ea3ed51ce271cb20eaa5120dddf63aca2c444a06，LocalCentralUnits 下 ArtEx.lean baffb36d76e9265f949f51597bf4aa9b226b3f60、CuspEx.lean 3c2550dd844817d87bf5eacae0fb1498df8603b0、GoodMap.lean 1223776d8052ec8c0e7fba84b94780fda55a60f2、JunkEx.lean f3c62285ff5d609ea0032c5f0be843451a897570、ExponentMulAbsPow.lean 0ef94a48be4acf09edadefd011f3110fa43caefe、CentralUnit.lean 457b406cc2652f723ff98927964e50d2a0f9a21b、ParUniq.lean 87d971db5f5faa95d960b55914583b51d6baf31d、RecTExists.lean 268786576f96cb5a2cea5fab2da4cf4f291c1116；Development/AutomorphicArithmetic/WhittakerHecke/TameInertiaCharacterFrobeniusConjEqPow.lean aa1a06aca447102686d4276eecc8273ef576ed4c。其余 ExtDim/ExtInj/ExtDepth/TypeIff 已在前版台账记录。本轮重读 RowSrc、Development、WeightOneGeometricRealization、WeightsConjBis 用以分离 Row0b 与 RecT。
- 质检：原编号章 8，文件内标签 252 个无重复，新增环境栈配对，新增 5 处 ref 均有定义，新增正文 5948 字符。经典有限域迹配对、循环群、Weil 群结构按名称直接引用，尚未核查纸本文献定理号。上一版 Actions 45575907505、45575907741 均失败；未提交未经编译验收的 PDF/log，未修改工作流。
- I 条件归约保持，II/IV/V 未新增独立证明；III 细化 RecT 尖点参数真实供给，但 typeEx/nameLaws/detByType、resEx/resBase/resIndep、junkData、extTw/extDual、Artin 识别及 Row0b 的 GeoOne/TLiftK 等仍待核验。第211章反例隔离、完整 Lean 内核依赖、专家独立复核及整本编译未验收。H 未无条件证明。


### v0.217 — GeoOne 群侧加权迹、层级归一化与真实 Hodge 谱供给（2026-11-25）

基线 226833c5a14f07c4f6729ea64441ef5b97191929。原地修改第541–548章及本台账，新增仓库文件0、编号章0。复用已有 Lefschetz 开闭分解、共同谱投影、Hodge 系数非零及 Plan→Pack 的证明，不重录。实际 GeoOne 的 KSAll.hodge 回链到 ksHodge_of_geo 的独立两个群侧输入。
- prop:geo-level-index-trace-548：实际 N'=NN1，KN_anti，a0/b0 同一深层 admitted；第一腿单位 tr，第二腿含 alpha 的 leg。HopOp 给同一 relIndex m 非零，OpTr 与 hodgePull_comp 给归一化，经典 Lefschetz 逐外幂系数求和后为 m^-1 Σ det(I-yA)/det(I-A)，FixK.hsum 的同一 m 消去，不混淆层。真实 FixK、正则支撑、alpha 条件未独立证明。
- prop:geo-marked-roots-reindex-548：可分根唯一枚举与唯一有效标记，非零有限支撑、各根分支保多项式保权双射，将标记和化为定型全根和；h0 排除可约项，hD 用第一个根分支保证有限支撑。CxCountRegMark 的 formCls/共轭类纤维双射、正比例、finite_fix_core、finite_pts_reg、唯一正线与 MoveDefInv 的奇秩和 G.a=1、测试函数共轭不变性保留，不凭多项式相同断言轨道积分相等。
- prop:geo-trace-support-548：群侧权重证书因式提出；trace_definite_forms_identity 允许项 hxi 与排除项 hvan/centSum_eq_zero 各自必要。PGroupTop 真实 k0、c、InvPolProps、MarkRoots、DPairPol、RootW 的 RootSumW/RootSumWOff 分支、逆根等模 q^-1、schW、DSumCongr/测试函数等保留。非零性不能由迹项相加自动推出。
- PHodgeTr 实际双陪集分解保留支撑，HopWord/AltLin/GeoStep/CxLin 重组同一 f；PHodgeEig 实际先选统一 k，再由共同投影 s(theta)=1 触发 Spec.hspec，取得另一个词多项式 a 与非零群侧迹，使用 wmul(a,s) 与 CoeffOcc；PKSHodge 的真实基变换、自然数值 g_j.fn 固定、sigma(f)/sigma(theta) 及 OccOf 送同一塔 HOcc，接 Plan.pack。尚需真实 FixK、MoveDefInv、RootW、Spec 非零供给、KSBc/OccOf、Steps、PlanEx。修正 v0.216 正文 CuspT 为十一项、LawsT 才为十二项。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations）：LefschetzSigmaSums/KsHodgeOfGeo.lean a7d61d0d4c186d70c262692c7344dacc013c7d83、HodgeTraceOfLefschetzAndGroupSide.lean 65c990e6ffacb42c8d79f1628f3cedb04e316d2f、PHodgeEig.lean fade68b09464cf4ee9663d1bb19e7ea34c3f5e33、PKSHodge.lean d260f4d4d933344b3439e4c8258342ceee55228b、PCoeffOcc.lean 0de0c7c6b016c4908f43adde02ebe9c1fdc4573b、PEigOf.lean 9a1f769f15c5e6a5ec8164e7e9baee0955ad18c5、PGroupTop.lean dd0ecda50c976367fc19cdcd903effb8e08c4d2e、PGeoStep.lean daed51e331fc1624218f383e6c7f29089478cc15、PHodgeTr.lean a8f89a2e09d504cae011cd0ec714a27fe06b94d3、PRootW.lean bdca1ef9a77e9245d88ee608bb408d3a59490ef1、DefiniteTraceForms/WeightedCountDefiniteUnitary.lean 3e0be200c195e7347f038f7ed2d3e207baa31f64；另 Foundations/EtaleClopenDescent 下 ComplexCountRegularMarkedPoints.lean 1cf52f1b2d97b91731020a45e3f6f0f47cca38ac、LefschetzFixedPointFiniteEtaleCorrespondence.lean e8dda5d174faa367dd7e786b98a5a68308efc83d、HolomorphicLefschetzFiniteEtaleCorrespondence.lean 5e48d68bd19325dec671134153387ad2e5a2f274、HolomorphicLefschetzFiniteEtaleIntegral.lean 9667312963099c67e466867e2db55d65d9bd853c；Development/AbelianVarietyTheory/Proofs/DivisorProofs 下 MarkWeightedFixedPointDefinitePairOddOfCounts.lean 8ef689a66d2896954d106b269a6cd552664b5d1d、MarkedFieldPairsSumEqDefinitePairsSum.lean dab6857425780c9a0318a4af9f39e18537e01436、LieModelBaseChangeMap.lean 1bf5f265e0963fd84ef463700492a03db83264e1。已录 GeoOneOfParts/PackExOf/MapInvMul 重核。经典全纯公式沿用既有引用，纸本文献定理号仍未独立验收。
- 质检：原编号章 8，文件内标签 256 个无重复，新增环境栈配对，新增 8 处 ref 均有定义，新增正文 5370 字符。上一版 Actions 45577282983、45577282641 均失败；未定位根因，不提交未经验证 PDF/log，不修改工作流。
- I 条件归约保持，II/IV/V 保留此前成果；III 细化 GeoOne 的实际群侧与几何迹接合，仍非无条件闭合。RecT、Row0b、TLiftK、VWin、TopG、FoldOK、MainX、LinkDIVt、终端 H、完整 Lean 内核重放及第211章反例隔离、独立专家复核、整本中文编译仍未验收。


### v0.218 — FixK 有限 etale 下降、固定点纤维及层指数（2026-11-25）

基线 fb3c321c57251b646f0d4ae32271c58ca5eb7547。原地修改第541–548章及本台账，新增文件0、编号章0。沿 GeoOne→KSAll.hodge→GeoStep→FixK_holds→tower_fixed_points_of_isogeny_data 反向核读。复用已有全纯 Lefschetz 与局部横截引理。
- prop:geo-finite-etale-cancel-548：分离非分歧 g 的图为开闭浸入，有限 etale 基变换给消去；满射 etale 源覆盖下 etale 下降，普遍闭由闭集逆像及满射，拟紧由有限合成的仿射逆像满射，proper+局部拟有限给有限。实际 PTrFEt 的中央 z、zh^-1、两深层 M/M'、三组合成及单位平移满射均保留，不假设 h^-1 admitted。AlFEt 与 leg 保留 alpha 非零。
- prop:geo-tangent-transport-548：真实模型同构搬运重合点和相对切矩阵，局部评值与微分核保持；PBridge 非空才比较 d=D.n-1+kD.g，空目标单独给空固定点集合。WtEq 的两个共轭根、eps、kap^-1/markOf、逆多项式归一化保留。经典微分函子性不代替实际模型存在。
- prop:geo-level-coset-count-548：H=K∩h^-1Kh，K'≤H，g=k1 h^-1 k2 时满足 hu^-1gu∈K 的 uK' 恰为 k1H/K'，数为 [H:K']；否则0。不假设正规性。PLevelChange 真实 fibre_bij、term_eq 的单位稳定子、EigSame、有限支撑及 relIndex 非零保留；与 PBridge.lev_eq 一致。
- prop:geo-fixed-fibre-sum-548：两个 Sees 见证商落在单位稳定子，故唯一；真实基点投影、hFb 的双向识别（反向需 Fl 非空）、hEq 及权和才给 SumPts。实际 hTan 只选矩阵，hdet 经 FixLoc 后才由 FixFinite 得有限性，防止循环。PFixLoc 实际 co、H、T、逆元标记、RegSep/InvMin/MinBridge、EigTop、OneAt/PowCorr/LocSum、CorrChart/PtFibre 非空见证仍保留；不能只凭可分性推出纤维非退化。FixZOf 用 LevelChange 送同一 m 回 v0.217，未无条件证明真实供给。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations）：IsogenyEtaleTranslation 下 TrFEtHolds.lean a3e818df91e70f94cfd4a892a0a89c3b2b38d9f9、TranslationFiniteEtaleOfIsogenyData.lean 9f8bd24166a803ba0b532e6109796a76541d239b、PBridge.lean 220f0d148a96c746e6abf2a47fd1de5c640907d6、PTanIso.lean ffa4cfe521cd3f8bd1a7540bc2da36adabbdab6e、TrEqRe.lean 0c9a659737eda9d53144b82ddf84b848288d4c73、PTrFEt.lean c0550af61b04bd1cb92d71376a3c13f235d18672、PDimUniq.lean 4952794333d550ea4d9ab122ae71dffb122af93e、PEtCancel.lean 8f991e532d3c9f716bc4843feeefb0468441d1b3、PDescFin.lean 32b04ce0a5af28525f7ca03cf8f83496fc54f067、PDescEt.lean b8281033ba3f4109d68698a66510c8b161142576、EtCancel.lean c03007feb14ac3b359bda89717a947b144cdaa51；SphericalCoordinates 下 FixedPointsIntBaseHolds.lean e980d8525fc5fa00077cec9699ab5ec21b2b0404、FixZOf.lean 23c187386779432b0125a26cbe2e2cfe0a51b99f、FixedPointsIntegralBaseOfUniformisation.lean 0f5a47498fd80ebd2c3c5b1fc9d0065534807b9e、PFixLoc.lean a8e0ff7572e068f7dfa4ae59aaa0456ae3cf0555、PLevelChange.lean 7b65959f6901e751ff7343f118c8c77465478611。
- 质检：原编号章 8，文件内标签 261 个无重复，新增环境栈配对，新增 2 处 ref 均有定义，新增正文 5537 字符。经典 etale 局部性、proper 拟有限、微分函子性直接引用，纸本文献编号未独立验收。上一版 Actions 45578990468、45578990428 均失败；build job 139083952270 steps 为空，日志重新请求404 BlobNotFound，不能定位根因，未改工作流或提交未验收 PDF/log。
- I 条件归约保持，II/IV/V 本轮未新增独立证明；III 细化 FixK 的实际必要接合，真实 GUnif、PDic/RDic、StabTriv、EigTop、LocSum、SysOf/RelComp/WitUniq/IsogFEt、MoveDefInv、RootW/Spec、Steps/PlanEx、RecT、Row0b/TLiftK 仍待核验。VWin、TopG、FoldOK、MainX、LinkDIVt、H、完整 Lean 内核重放、第211章反例隔离、独立专家复核及全文编译未验收。


### v0.219 — EigTop 双重非退化及 LocSum 环面局部权和（2026-11-25）

基线 64ff48e4e92ac8a76c9ffff91cb78da78c52dcc4。原地修改第541–548章及本台账，新增仓库文件0、编号章0。沿 FixK→FixLoc→EigTop/LocSum 核查实际输入，复用既有固定点纤维与层指数。
- prop:geo-even-integrality-548：真实周期整格与 ga 的首一整特征多项式给 H 特征值代数整数，alpha=2x 使 1−tau(alpha)v=0 蕴含 1/2 为代数整数，矛盾。非零 alpha 用于 AlFEt，偶整除用于非退化，不能混用。H=I、alpha=1 为缺失前件的反例。
- prop:geo-marked-ball-spectrum-548：实际 Rosati 虚部等式经实张成及乘 i 给完整伴随关系；共同基 S、N=S^t M bar S、Q=bar S^t C^t M bar S，Q 对称且仅共轭类型非零；唯一 i0 与共轭类型 J 给行坐标同构，N 的 i0 列及正定性给 Q_i0j=B_i0j N_i0i0。T 特征值 mu/bar(v_j)，可分完整根多重集给球面非退化。RootsFull 的 evFull、PowSumRat→NewtonPoly→同一首一 psi、清分母 q(H)=0、KillsMat/IsMinOf 给 chi|psi、同次数等式保留。FibDet 同一基，ProdTy 按类型重排，明确只共轭 D_Theta(1)，不共轭 y。未以矩阵代数替代真实谱输入。
- prop:geo-affine-fibre-tangent-548：真实周期变形 P_b(x)，固定点代表差 Theta z0−z0=P0(x0)，用变化后的 P_Tb(x0) 清平移，微分下三角交叉 R=−C(Tb)bar(P0(x0))，行列式分解不要求 R=0。实际 LocTan 的 PerNear、BaseImm、PtImm、PtHol、TanChart、CorrChart/PtFibre 保留。
- prop:geo-torus-exact-locsum-548：固定点群 (I−Theta)^−1 Lambda/Lambda ≅ Lambda/(I−Theta)Lambda，直接用 Smith 指数公式及复线性实化行列式，固定点数 |det_C(I−Theta)|²。LocSum 的实际 PtFibre 满射、同点等价、第一腿纤维单射及唯一代表 Fz 保留。非零分母下权和 D_T(y)/D_T(1) * D_Theta(y) * conj(D_Theta(1))，不遗漏复共轭因子。接回 FixLoc/FixK，仍待真实几何与谱前件。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SphericalCoordinates）：PEigTop.lean 033bff8d183c3b1e007aef1242c6c9b73ad2ae60、PLocSum.lean 08e294daed0cd6135bb39183146d62bbcf2eb2b0、PEvIntegral.lean 0029030fe8e490c3908fc8b05926cfe55fed9a9e、PBallChar.lean 7bcd7c44727acab39c7c540540ae3da71b503146、PTorusCount.lean 1d0755316073af7a5e06ab786a8f9f72c650e157、DetOfCharpoly.lean afb0ca35897eaab3005dea159b58e19791356ea4、ProdTy.lean 09a862b50e05a3f20b50aa6ef3d43b23b4836e1d、PFibDet.lean 7669ef9cb8b23cbaefccc7425d320282aefaf7a2、PLocTan.lean 2a220308ed990abbf6a9cc3ca23192e46cb85eb9、DetOfCharpolyHolds.lean 455b87d0f6523eb2f72ca6661709f178a54c98f8、PTspDiag.lean 4a19486ed26b8c7e66a7000a78bd2c84dea73c3b、RootSumWOff.lean b8943ecf79f85581ed4c405ad6c2ecba632ea634、PRootsFull.lean 7bd274211402612df5947fa1051880aa4065ade5。经典 Cayley–Hamilton、代数整数、Smith 指数、块三角行列式直接引用；纸本文献编号未独立验收。
- 质检：原编号章 8，文件内标签 266 个无重复，新增环境栈配对，新增 4 处 ref 均有定义，新增正文 6263 字符。上一版 Actions 45579782662、45579782897 均失败，编译根因未定位，不提交未经验证 PDF/log。
- I 条件归约保持，II/IV/V 本轮未新增独立证明；III 细化 EigTop/LocSum 实际前件；DiagExists/PowSumRat/IsSig、真实局部坐标和几何供给、MoveDefInv、RootW/Spec、Row0b/TLiftK、RecTExists、VWin、TopG、FoldOK、MainX、LinkDIVt、H 仍待核验。完整 Lean 内核重放、第211章反例隔离、专家复核、整本中文编译未验收。


### v0.220 — 实际周期格有理化、共同对角化与数域谱下降（2026-11-25）

基线 e5a87372d315afe020cd16457cd99e17115dda37。原地修改第541–548章及本台账，新增文件0、编号章0。沿 EigTop 的 DiagExists/TypeCount/RootsFull 反向审计，合并传统线性代数证明；保留源实际接口。
- prop:geo-rational-period-548：R=O_F，L 有限自由整数模，P 单射、离散满格，U=L⊗Q 为 F 空间；实同构及相容性给 KillsMat 双向零作用。先共同对角化整数环可分作用，再在每个角色块用 tau(chi) 可分性对角化 H；不重复 HSepOf 的交换代数 Jordan–Chevalley/幂零提升。含幺角色的核若非零含非零整数，故延拓到分式域。实际 IsMinOf 需清分母回传零作用。
- prop:geo-trace-dual-descent-548：非退化数域迹配对及可逆嵌入矩阵唯一下降 b，整数加权迹只给逆不同，不自动给整数环成员。TraceLat 在同一实格基上给整数迹=复迹+共轭复迹。
- prop:geo-type-multiplicity-548：IsSig.tr 的实际迹证书和嵌入矩阵逐项识别类型次数；指定类型维数1，其他共轭对次数和 n，保留 pos/cx/eps。MarkDiag 由一维空间给唯一标记特征值，非任意谱非零假设。
- prop:geo-full-spectrum-descend-548：同一 U 的复化与 W⊕bar W 相容，F⊗C=∏_tau C；每 tau 完整根多重集 E_tau⊔conj E_bar_tau 是 g_F 的实际特征多项式在 tau 下的根。b_j=Tr_F(g_F^j)，不对各嵌入另选下降见证。源 PowSumRat 用整数自同态 c ga^j、TraceLat/TraceDual，NewtonPoly 用 Newton 恒等式，RootsFull 用 KillsMat/IsMinOf 及首一同次数；传统证明直接取 F 特征多项式并保留精确对应。实际满次数及可分性、IsPeriod/IsSig/IsMinOf/FixesPer 几何供给尚待审计。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/SphericalCoordinates）：PDiagExists.lean 4a8f28bcda2622dfc7681962e9f4abe5fc45f563、PPowSumRat.lean 6f48d7ab792cf68d3bd97178baa3b95a8b9d3834、PNewtonPoly.lean bbbdeaf3f6a739f4c44f13e8d91a69199fd9ddf2、PTraceDual.lean e41c6da355c40025f54de2642a742b8fa958ccc7、PTraceLat.lean 26943f81f9b834cd3dce3eee7902c7c5a77ba639、HSepOf.lean 43f12211e4b9ddfe15c4782158d9f8319e9ceaa0、PKillsMat.lean f3168337820e78025baadc022b439c26cbca9396、PTypeCount.lean 5eae1cef4000173ab45515e39c51b77775149b6d、PMarkDiag.lean b48565d679200ce7735e655003e9e1a9e72a4c6d、PSimDiag.lean 5a5707df1f75bb79d645c9e362791ea47abe86e0、PExtendEmb.lean 9875ff7cdda2f0fbee60365bd25fac5ee8792d6c；重核 RootSumWOff.lean b8943ecf79f85581ed4c405ad6c2ecba632ea634 与上一版 PRootsFull。经典可分标量扩张、共同对角化、迹配对、Newton 恒等式及 Cayley–Hamilton 直接引用，未独立核对文献定理编号。
- 质检：原编号章 8，文件内标签 271 个无重复，新增环境栈配对，新增 8 处 ref 均有定义，新增正文 5910 字符。上一版 Actions 45583223500、45583223653 均失败；未定位根因，不提交未验收 PDF/log。
- I 条件归约保持，II/IV/V 本轮未新增独立证明；III 的谱下降代数链完成条件式合并。真实几何签名/最小多项式供给、局部坐标、GeoOne/Row0b/TLiftK、RecTExists、VWin、TopG、FoldOK、MainX、LinkDIVt、H 仍待核验。完整 Lean 内核重放、第211章反例隔离、独立专家复核及整本中文编译未验收。


### v0.221 — VWin 内外素数总量与统一指数（2026-11-25）

基线 91e013aa34bc3277ae0a98a303a8d888ead7e75b。原地修改第541–548章及本台账，新增文件0、编号章0。冻结 v0.220 已条件式重构的谱代数，转向 IV 主干。真实 VwinOfRow→TopMainZj→WindowBoundOfLiteratureLevel→HV.Core.of_four_alt→vwin_of_counts→PointHV；明确四项计数、PropZ、LemmaK、ThmBab、ThmBcFree 等不同入口。
- prop:vwin-sumback-finite-548：扩展自然数逐层先证明有限、E=eO 正且有限后除法；统一 I0 覆盖层指标，损失项 |I0|Σb_e。RedAll 的 lossAll 含 Chr.loss 和素因子数乘指数赋值，RedPrime 无损依赖 l∤H.index 及真实 partModel/signLe/eigV/vLe，不以 l≠2 替代。
- prop:vwin-inner-aggregate-548：M=Nt、q=h.q=chi.N，O 是跨层奇阶 chiP 角色并集，HostOdd/xCard 给 |O|≤q，CountIV 给整层和 B+M^a，不再乘 t。II/V/Vs 给逐项 L v≤M^(2b)，损失 ≤M^6，C=C4+2 max(C2,C5,C6)+9+l chi.N，得 M^C+CB；C 先于 Host/t/B/E。保留实际长度有限性与计数输入。
- prop:vwin-outer-aggregate-548：固定层 I 分支调用 CountI 整个有限素数集总量（单点仅证有限），非 I 有 l−1|2e，l≤2t，每层至多 2t 个素数，每素数 ≤N M^(3K)，K=max(CZ,C2,C3)，得 M^(C1+3K+4)，不引入任意 |S| 因子。RedPrime 的 l∤H.index 来自 bchiFacts。非 I 集合随层变化。
- prop:vwin-point-uniform-548：固定 chi、j 后 D=Σ_bad C_l，k=|Bchi|，C=C0+D+k+kD；Bernoulli 直接给统一 M^C+CB，空坏集单独处理；全奇素数逐层有限与任意有限集总界是 VVplusLe 的两部分。ThmHV 固定 j(l)=Nat.log_l(K.Rl(l,Lchi))+3，回接已有同一 Y 与 B=exp(x^(4eps/5))，hostCond 给 M=condF(E)t(x)。未将 CountI/II/III/V 等标记为已证。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic）：AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases 下 VwinOfRow.lean 4cba179acd45ac08d3cad21f51c9b9d62715a9a4、TopMainZj.lean 23b7a05606074da30e6f8eb3b3821e877a968d3e、WindowBoundOfLiteratureLevel.lean 01c499108485b16d33791a9e46fbb1e2af865522、HVCore.lean f4b900eb48df14f16eea03d08b7d9ef077f3d4a1、PublishedHypothesesFromPatching.lean 8a57b35c343ed717c225b04710c835f102deaa3b、KatoTwoWOfPublishedH.lean 173e543c2fd302a44a7ab1aca9b9d4167d0097c4；AutomorphicVarieties/HeightAndVanishing 下 JointWinOfCounts.lean 2f86e49421d870aa158af11ad1388da80b5d70d1、ThmHV.lean e5d8b97420078b2d97086d847f6db8e2c8953e63、FinalLe.lean a5962f0dfe251e6b4db935e87d7c15aacf279d2e、SumOut.lean 781726edc101d9f7bfae6b49bf68a1d1f1f67ee5、PointArith.lean 494089e0cce2cf2e342ae05b6e2a69d52413f7aa、LayerLe.lean 88eec332233203a9222b50ad7e77772490b3cce0、RedAll.lean 6103fbe7aa2f79611d9507d812e14dba62aa0a07、RedPrime.lean 9b5f1ab583d11365a37d6db8b573168f825ecbe7、Cases.lean eaa06b3c40b9fd0ba585e0ee18ae3e551be465ba；AutomorphicVarieties/CharacterLevelBounds/SumBack.lean a7171f896bbf50f4260bf9b8da6f912c2e08f33d；CharacterBoxes/ZeroFreeAllOfTopG.lean 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1。重核 CountIV/Vs/Z。Bernoulli 直接引用，未独立核对纸本文献定理编号。
- 质检：本文件原编号章 8，文件内标签 276 个无重复，新增环境栈配对，新增 4 处 ref 均有定义，新增正文 6265 字符。上一版 Actions 45583721353、45583721323 均失败；未定位根因，不提交未经验证 PDF/log。
- I 条件归约保持，II/III/V 本轮不扩张；IV 的计数总量合并给条件式证明，真实 CountI 全集加权界、CountII/III sp4In、CountV、LemmaK/ThmBab/ThmBc、PropZ、RedAll/RedPrime、Row0b、RecT、TopG/同族尺度、LinkDIVt 等仍需核验。H 未无条件证明；完整 Lean 内核重放、第211章反例隔离、专家复核、整本编译未验收。


### v0.222 — CountII/III 辛刚性与真实伴随消失切口（2026-11-25）

基线 8ed966983af489743d01d98ba1d8a756f7b1f417。原地修改第541–548章及本台账，新增文件0、编号章0。重核 CountI 实际 U3.countI(CorGK)，既有第542章双辅助素数、同核轨道与统一非零整数已覆盖总量，不再重复；HeightAndVanishing/CountI.lean 的旧 CorG 不当作真实终端。转向 CountII/III 共用辛刚性。
- prop:sp4-equivariant-projection-548：dagger=J^-1 X^t J，P=(1−dagger)/2；真实 GSp 乘子给等变性，R=A P+eta A(1−P)，PA=RP、PR=AP；负号分支 Q_g=Jr(g)^−1 给 R_gX=−Q_g^-1 X^tQ_g，配对 r(g)^t Q_c r(cgc^-1)=theta(g)Q_c。二次域符号直接引用经典 Galois 理论。
- prop:sp4-bk-tangent-inner-548：tanBK 的实际辛值连续余循环经 P 保持惯性余边界及 B_cris 张量余边界；先验证 IsAdOf，才调用真实 R 的 Selmer 消失；z=RX−X 再投影，Y=−P(X) 得 Z_g=Yr(g)−r(g)Y。非一般 Bloch–Kato 消失，真实 exists_cm_field_twist_h1 尚需审核。
- 实际消失源：level/ptIn→spPt→同一 Tower/Fit/Deep/Link/点→T.L 不可约传到 T.K→严格权 e≥2、autKQ0/autQN'/freePUA→可解基变换及 WitA→AdjointVanishingGsp4RigidPoint 的 factor_abs、nice0four、AdZero→adDown。ThFinal/AdLOf/TCoreOf 使用实际普通局部条件、极化归一化、OrdVan2Alt、PhiAll；不可把伴随消失当成经典事实。automorphic_of_gsp4_rigid_solvable_galois 的证明项依赖尚待核验，不以名称推断循环或无循环。
- sp4In0→sp4In_alt→main4_alt 的 SeedII/IV、PMEx、Ferrero–Washington、真实四维塔与降链仍为输入；sp4Main_alt 九项输入保留。main_big 先取 NumberSp4Alt 的统一 C,A，再 arith 固定 chi 指数；同一 D/dataEx/hA/shaEq/exModel，实际 nII/nIII、p1、m0、层 l2^n' N p1、pZero 离层、Ineq 与 coefIndep，接回 v0.221。真实 CountII/III 未无条件证明。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4：HeightAndVanishing/CountI.lean 0075a75eb866984f83cfd0c8d639f309557c9cc8（旧支核对）；AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases 下 LinkedUnlE.lean 01ff1f8cd56f56488e044a35443a8eda3d5d0e3e、AdjointLiftingOfCohomology.lean bf3079c04320afb2abe45ddca29351c091f2367e、Sp4In0.lean cb4fa4d18899553bec93e4b506f1e909aa7396fb、Sp4In.lean df8e61fbf939167740a34b956a791b1648b6b4e8、RigSp4.lean 3551153a7db2dab9024d650ae68ac1a511138cfc、ThFinal.lean 9fe53935d841b9439d38f29fdc844a48ed70d876、CuFinal.lean d12a91f556d6d3c52b7db2f6f3b2b68c4fabb1cd、ExistsCmFieldTwistH1.lean 6c9b9c79a8bbf6360831637eb88157a2443e2a69、ConductorAtMapInjectiveCoeff.lean 405273b645350912160052c08191fb034656dc2e、AdjointVanishingGsp4RigidPoint.lean 9028549b805f0771cc3d1393982a002a21ecd79d、TCoreOf.lean 118ed364d436cd0e7153e12f6430487eba9fcd39、AdLOf.lean 9c20444e8d122e5f6a73c880239671ba9e128aae。经典二次扩张理论按名称引用，精确文献编号未核验。
- 质检：本文件原编号章 8，文件内标签 279 个无重复，新增环境栈配对，新增 5 处 ref 均有定义，新增正文 5067 字符。上一版 Actions 45586403546、45586404342 均失败，build job 139109013487 steps=[]，日志404 BlobNotFound；未定位根因，未修改工作流或提交未经验证 PDF/log。
- I 条件归约保持，II/III/V 不扩张；IV 细化实际辛刚性，仍需 OrdVan2Alt、PhiAll、adDown、真实塔、NumberSp4Alt、NumberU3U、OneCharU、LemmaK、PropZ、VWin、TopG 等。完整 Lean 内核重放、第211章反例隔离、独立专家复核、整本中文编译未验收。H 未无条件证明。


### v0.223 — OrdVan2Alt 迹导数计数反证与 PhiAll 有限性（2026-11-25）

基线 d495a2416af4b35ebafff6339906267784a58310。原地修改第541–548章及本台账，新增文件0、编号章0。沿实际 TOrdVan→nmAbs→THidaX→TCoreO→Count 及 TCoreOf→PhiAll 回链。
- prop:ordvan-trace-inner-548：d(g)=z(g)r(g)，迹零及满矩阵张成给导子良定义；直接引用矩阵代数内导子，得 z(g)=r(g)Yr(g)^−1−Y。nmAbs 的同一 Q、非零 a、整化 z0、pairDual/derOf、shr2 保持实际迹/旗/权惯性条件。不能以 tr(z)=0 替代 tr(zr)=0。
- prop:ordvan-dvr-count-548：c 非零，v=val(c)，k=vD+C+1，m=v+k；核 ct_i∈π^m 导出 (O/π^k)^(D+1) 注入有限 S，指数差恰1。Count 实际 D0=D+nT.q，c=c1c2c3d，d=δ0(tr(g0))，同一深层由 hB 与 split 的 eventually 交选取。权方向由 trPsi 及原导子权惯性零，额外素数方向由 twoPowerModulus、split 与 ta 在 β 的群映射下为1，原方向由满射提升 g0 识别；hB/coc/trPsi/split 的真实供给仍未证明。
- prop:ordvan-unipotent-kernel-548：Cayley–Hamilton、剩余 l 次幂、几何级数递推，M^(l^(n+m))≡1 mod m^m；开正规核的统一幂及 Krull 交给 PL 核平凡。TCoreO 实际 arPl/hLev/CA 生成、has_operator_statement、etOf、b1O 等仍须核验。THidaX 的真实 Hecke 理想与算术点包含不能省略。
- PhiAll 直接以连续 Shapiro 引理将开子群字符有限性归约到有限系数模 H1 有限，PhiSub 开性传递；真实 gf/lf、S' 含 l 位，源 PhiGS/PhiDec 对应陪集置换余循环；有限性不是消失。TCoreOf 的 regDet、Free/epsDec（同指标与异指标分别）、Det.polNorm 同一全局余边界调整保留。
- 循环核查：AutomorphicOfGsp4RigidSolvableGalois 直接证明体调用 solQ(solC_alt H H.cyc)，未直接调用 rigSp4_alt 或 AdjointLiftingTheorem；传递依赖与公理未验证，不能断言无循环。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties）：ModularityArgument/ThresholdArguments/DenseThresholdCases 下 OrdVan2.lean d2826a69c4279b23a614147b5a947b2ef8533367、TOrdVan.lean 62344a2c95c533cc4e219a5900f881e9bde8af46、TCoreOf.lean 118ed364d436cd0e7153e12f6430487eba9fcd39、TCoreO.lean 5f44dfada0d4a47cbddec7b50faf49bbc60bb6c7、THidaX.lean 30ae3a0a3dbbb2268eced69477d9f0d510730e72、AutomorphicOfGsp4RigidSolvableGalois.lean fb890dc8318c107199b9872a76e2a5f7404aea2f；WeilGroupCharacters/WeilCharactersModular/PhiAll.lean 9d977ed28d4caf418393b0834a420ec48670ec02；PatchingModules/DeterminantPadicFree/PhiSub.lean bb1086b3c5b788e209f2962d2137fa3a86663c7e；PatchingModules/ChebotarevFamilies/PhiGS.lean f97b3c3023e651ae20fc6bfbd7ecb351ab8a57eb、PhiDec.lean c9f63e3627e1e3826eb69e022bf2c82a3eba6f88；TheoremsMuLinked/GaloisRepresentationTypes/MapRingHomSingleMulPartialCharpoly.lean e6c1c6fdeb90d242db0de6badc9e5eb00bf8cf0c；TheoremsMuLinked/NormsAndPolarizations/TrZero.lean 53c46928436976ba7c16779eb111491582a211e7。经典内导子、Shapiro、DVR 长度、Krull 交、Cayley–Hamilton 按名称直接引用，纸本文献定理号未独立核验。
- 质检：本文件原编号章 8，文件内标签 283 个无重复，新增环境栈配对，新增 2 处 ref 均有定义，新增正文 5950 字符。上一版 Actions 45588954490、45588954359 均失败；未提交未经验证 PDF/log。
- I 条件归约保持，II/III/V 不扩张；IV 细化 OrdVan2Alt 实际迹导数切口，仍需 hB/b1O、split、coc、trPsi、etOf、普通点、adDown、solQ/solC_alt、NumberSp4Alt/NumberU3U、VWin、TopG 等。完整 Lean 内核重放、第211章反例隔离、专家独立复核、整本中文编译未验收。H 未无条件证明。


### v0.224 — b1O 普通余循环计数与统一维数指数（2026-11-25）

基线 56fe9276ef68dba20e1dc60c549f727a02fc8b80。原地修改第541–548章与本台账，新增文件0、编号章0。实际 b1O→b1absO→oneLevelO，复用 v0.223 迹导数反证，不重证。
- prop:ordvan-local-flag-count-548：上三角坐标按 j−i 递增取核，逐坐标为角色 psi_i/psi_j 的余循环；保留 oneCntO 的 chi≠eps（异指标 N1，同指标 eps_ne），模幂允许相等。B+Zbor 的满射核包含上三角矩阵的图，得到精确消去因子 Q^{m(n+choose(n,2))}。
- prop:ordvan-centralizer-smith-548：有限线性方程 Smith 形给 Q^{mr+sum min(a_i,m)}，真实 Eig 的单谱仅在分式域保证中心化子秩 n，不假定模幂单谱。h0qO 采用此经典短证明替代循环向量；h0v0O 保留 N4。
- prop:ordvan-odd-invariant-count-548：T(X)=−AX^tA^-1、T²=1 给 A^t=uA、u²=1，严格上三角 U→A(U−uU^t) 单射入固定子；真实负号 involution 的 d 个因子给 Q^{m choose(n,2)d}，不预设全体固定子为同一对称矩阵空间。
- prop:ordvan-b1-exponent-548：实际 GWCnt 全局不等式代入局部 locSup/unr/locQ、对偶 S'≤B'Q^c2 及无穷位因子，使用 SelTr 与像核 B*c_i=|M|，精确消去得到 Q^{m(nd+nq)+c1+c2+c0+sum Cv+sum Cj}。d=sum dv，q=T.q；真实 Cnt 由 arPres/presCnts 组装，非仅局部维数相加。
- 对偶统一性：DualNO→traceZero twisted→dg_abs/solCnt，保留完备性、无挠、模1有限、DetO 完整核逐元素扭量、有限生成统一化以及 scS_stab/scS_lim 非提升截断解控制。DetO 自 DetQ 的有限无挠模对偶泛函下降与极化对称化；DualNO 保留 phEqO、ta/descendO、TwB 提升与 cCount。常数先于 m，深层逐 m eventually。尚需 scS_stab/scS_lim、DetQ/regDet、descendO、oneCntO、gwCntBare 真实证明审核。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读（相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties）：TheoremsMuLinked/GaloisRepresentationTypes 下 OrdinaryHeckeAlgebraIntegral.lean 4bab84640d6a0f243eff0820e61e1b9a60599104、TpSingle.lean 2fe275d754202bcc28a9446305e6437875bca49f、DerAdjoin.lean fe40f96602595666917a83ce120b5dd564934648（后两项本轮核读但未重构）；TheoremsMuLinked/CyclicReductionCohomology 下 ResidualRepOne.lean 1852ace01443ba49ce2d623ed33204afbe64140a、PresCnts.lean 288178d1d421241188648cb859e943f9e75d0a8e、DOSmall.lean 8285d39c8cfb2b503773fabc9c3e0a9613d30c9a、OneLevelO.lean 9ea72f5e2ce9566f6d5e4c61af3588b032ef40e7、DualNO.lean 8a492f0fdd04610ca0bb41e1fbf96e0ed90ffca2、DualPair.lean 4f7093304e49fdcae02d0404e54314a92f9f6ea5、NcardTraceZeroTwistedCocyclesLeCoboundariesMul.lean d448101c10af8818808745ec3f33447dc6b02249、LocSup.lean 611d736f3ebcfdc6401e891adfbaa8ee64844e43、CountFix.lean 5cd0701eb9a546ef12f3db4fefebeed1e395108d、PsiCont.lean a9b13e30971df8d848b2b3278dc7a3c7b9fe79c1、ExistsCyc.lean d72e758e523784ab10acafb0433a72754e7f7ff1；PatchingModules/DegreeCountCohomology/SolCnt.lean d09091d81b567dc070db31b79301d728998254a4。经典 Smith、矩阵中心、像核计数直接引用，精确文献编号尚未独立验收。
- 质检：本文件原编号章 8，文件内标签 288 个无重复，新增环境栈配对，新增 4 处 ref 均有定义，新增正文 5681 字符。上一版 Actions 45589706294、45589706131 均失败，job 139120338244 steps=[]，日志404 BlobNotFound；未定位根因，不提交未验收 PDF/log。
- I 条件归约保持，II/III/V 不扩张；IV 的 b1O 局部计数及总指数条件式重构完成，真实全局对偶、截断对偶界、实际层供给、split/coc/trPsi/etOf、NumberSp4Alt/NumberU3U、VWin、TopG 仍待验证。H 未无条件证明；完整 Lean 内核重放、第211章反例隔离、专家复核及整本中文编译未验收。


### v0.225 — SolCnt 截断对偶解的统一计数闭合（2026-11-25）

- 基线 a00ff6f48c49449956f7267e7e549ce29dca8e79；正文提交 f939b3a517ffe71fcdfb9337fb25187ce9676455。原地更新第548章与本台账，新增文件0、编号章0。
- 反向链：IV 的 Count → hB/b1O → b1absO → oneLevelO → DualNO → ncard_traceZero_twisted_cocycles_le_coboundaries_mul → dg_abs / solCnt。仅重构必要截断计数，未展开无关引理。
- prop:ordvan-solcnt-uniform-548：用 S_m=Phi^{-1}(pi^m D)、Z_m=S_m/pi^m C。模一层有限 Q^a 给 |Z_m|≤Q^{am}；靶无挠给除幂；有限降链稳定的是 S_m 的模一层像，不是 S_m 本身。scS_step 逐级逼近，scS_lim 用完备 C 和分离 D 得 S_{m0+j}=ker Phi+pi^j S_{m0}。K/piK 嵌入 Z_1，完备 Nakayama 给 r≤a 个生成元；逐元素扭量统一为 pi^s K⊂B，得到 |Z_m|≤|im B| Q^{rs+am0}（含小 m 与 m=0）。不假定截断解全部可提升，不要求 D 完备，也不要求 C 整体有限生成。该常数与源的 N+P 取法不同，但满足同一存在性及统一性结论。
- dg_abs：C 为每个模幂归约均局部常值的矩阵函数；逐点除 pi^m 后借更深层局部常值性保留 C，故归约核准确。逐点取极限证明完备；集合截面提升有限层函数而不强迫整系数方程成立。dgPhi 实际三族方程（扭曲余循环、极化、全部指定迹）均在同一层归约；B=dgB∩K∩C，归约仅需包含于 TwB。模1有限性取 finTwO/PhiCond，完整核扭量取 DetO，非零标量经 DVR 单位消去。由 solCnt 得对所有 m 的统一对偶界；两项源的抽象传统归约完成，前件不作无条件声明。
- 固定上游 [7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)，实际重读 SolCnt.lean d09091d81b567dc070db31b79301d728998254a4（scS_div/fin/stab/step/lim、sc_kerfin、sc_unif、solCnt），NcardTraceZeroTwistedCocyclesLeCoboundariesMul.lean d448101c10af8818808745ec3f33447dc6b02249（dg_abs、dgPhi_iff、dgPhi_nat、dgB、末定理）。使用完备 Nakayama、DVR 长度、有限群像核计数；纸本文献定理编号未独立核验。
- 静态质检：正文原8个编号章，289个文件内标签不重复；新增环境配对、新增1处引用存在；新增4015字符。未运行整本 XeLaTeX 或 Lean 内核重放，不提交未经验收的 PDF/log。I 条件归约保持，II/III/V 不扩张；IV 的截断统一计数闭合，仍需 DetO/DetQ/regDet、finTwO、descendO、oneCntO、gwCntBare、split/coc/trPsi/etOf、NumberSp4Alt/NumberU3U、VWin、TopG。第211章反例隔离、专家独立复核、全文编译仍未验收。H 未无条件证明。


### v0.226 — RegDet 有限检测、DetQ 消去与 DetO 整系数下降（2026-11-25）

- 基线 18893a64f758975207f85af9ae88c30c2277b054；正文提交 4fa5cd3981071f95811e3c2aaf71941d28aa3851。原地修改第548章与本台账，新增文件0、编号章0。
- IV 反向依赖：DualNO → SolCnt/dg_abs（v0.225）→ DetO ← DetQ ← regDet。prop:ordvan-regdet-finite-548：固定全部扭曲连续余循环有限维空间，有限交最小维数选正则元素族，独立于被检测余循环；N3 以连续性从正则元迹零传到 N=F.G' 全体。TypeI、Burnside 给 N 上矩阵张成，复用既有迹零内导子命题。扣除余边界后 w|N=0，比较 xg=g(g^-1 xg) 得矩阵中心性；交换子在 N 且角色在 N 平凡，比较 gh、hg 得 (chi(h)-1)w(g)=(chi(g)-1)w(h)，以非平凡 chi 消去。DetQ 的极化限制未被该步使用，不反推 TypeI/N3。
- 有限维供给：固定 intModel 的整模型，模1有限剩余余循环与除 pi 保持连续性给 L/piL 有限，复用完备 Nakayama 取固定整生成元。CocField 的实际增广矩阵表示调用 CompactRepField 有限扩张定理，不把一般紧集误认为有限扩张。逐余循环取可能不同的 O' 与非零 l^u，有限无挠 O 模自由给基坐标余循环，l^m 连续性传至 pi^m；全部落入固定有限生成元的 k 张成。仍须核验 intModel、CompactRepField、locallyConstant_cocycles_finite_of_phi 实际证明。
- prop:ordvan-deto-descent-548：l=u*pi^e 的范数控制保留连续性；把 1 与 Y 条目张成有限无挠 O 模，以同一对偶泛函 lambda 得非零 a=lambda(1) 与整系数 Y0，满足 az=dY0。极化伴随 dagger=P^-1 X^t P 为对合；极化乘子在共轭中消去，chi(c(g))=chi(g) 给 az=d(Y0^dagger)，取 Y*=Y0+Y0^dagger、b=2a。混合特征保证 b 非零；实际源 l≠2 保留，不把非零2误作模层单位。DVR 非零标量分解接回 SolCnt，下降标量可依赖 z，统一指数由上轮有限生成取得。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，实际核读（相对 TheoremsMuLinked）：GaloisRepresentationTypes/RegDet.lean ec11b5520764aba76f59a564cfadfb95120fabf7；CharacteristicPolynomials/FinDet.lean 89f57c48ec5d728d464dd625a3784d85acafe464、DetGCentral.lean 257f91268ae10e66b9d655cd11d80e3519acd6f0、FiniteCocyclesMatrixRepresentationOfPhiCond.lean 4753decbdb1946fddb4b61082569e21f66836b5c、FiniteCocyclesColRepOfPhiCond.lean 71f442f58847694be4236b733210879845dfa79a、ContinuousCocyclesFgIntegralOfPhiCond.lean 52ffca2754d5dc76bc3edafdc726052b74a9f6b2、CocField.lean d5b12728a07852b46b2402a193b95c359d24d320；CyclicReductionCohomology/DOSmall.lean 8285d39c8cfb2b503773fabc9c3e0a9613d30c9a。经典 Burnside、DVR 有限无挠模自由、完备 Nakayama 直接引用或复用，纸本文献精确编号未独立核对。
- 静态质检：原8个编号章、291个文件内标签无重复、2个新命题环境配对、新增4处 ref 均有定义、正文新增5622字符。I 条件归约保持，II/III/V 不扩张；IV 中 regDet/DetQ/DetO 条件式传统归约与连续余循环有限维归约完成。仍需实际 TypeI/N3/PhiCond、intModel/CompactRepField、finTwO、DualNO.descendO、oneCntO/gwCntBare、split/coc/trPsi/etOf、NumberSp4Alt/NumberU3U、VWin、TopG。未运行整本 XeLaTeX 与 Lean 内核重放，未提交未验收 PDF/log；第211章反例隔离、专家独立复核尚未验收，H 未无条件证明。


### v0.227 — 有限扩张、整模型与 DualNO 共同深层计数（2026-11-25）

- 基线 d178f2a20a632594ff4d352ca0c10ac1051362ce；正文提交 030af34815157c342ef3add51401f320168feffb。原地更新第548章与本台账，新增文件0、编号章0。
- prop:ordvan-compact-field-548：代数闭包中以 Krasner 与代数数稠密性构造可数有限扩张覆盖族；矩阵及逆矩阵条目定义闭子群，Baire 选开子群，有限陪集代表的条目与该域合成，给全部条目同一有限扩张。严禁把一般紧集误认为有限扩张，严禁混淆代数闭包和完备化。统一清分母 d 后取稳定格 sum_g r(g)O^b，包含 O^b 且包含于 d^-1 O^b；DVR Noetherian 与自由模性质给整模型，逐模幂连续性由拓扑相容给出。
- prop:ordvan-finite-cocycles-548：有限作用核开、商有限；特征 l 系数余循环由作用核上的连续同态及有限陪集值决定，PhiCond 与对偶分离给有限性；乘 l 的纤维为 l-扭子陪集，归纳到 l^m。PhiCond 传开子群，omFacts/adExP 给实际 Tw 的有限性；固定层有限不等于统一计数。接回 v0.226 固定整余循环生成元。
- PL/phEqO：开正规子群族有限交稳定，紧性给幂进入开邻域；原表示杀 PL，先取 l^e 幂杀矩阵，再取 l^m 幂杀圆分角色，再取 l^m 幂杀余循环，得共同开核。正规核有限共轭取共同指数，保留 PL 条件。T.ph_lim 给 ph 与 sg 相差共同核元素，sg_mem 给角色1；对固定 m 的有限 Tw 和有限 j 取共同深层，零余循环保留矩阵与角色比较。不交换常数、m、N 的量词。
- prop:ordvan-dualno-transfer-548：归一化 z(c_N)=0，ta 作用平凡且共同局部见证给零值；共轭、PL 及 T.ker_le 使 z 杀层核。紧到 Hausdorff 连续满射为商映射，下降函数局部常值，指数二核满射，极化由 IsAd1 与 eps(c)=-1 识别；归一化余循环由指数二核限制唯一决定。ph 比较与循环迹给注入受限 Tw；对称见证反向覆盖 TwB 的归一化层余边界；2 可逆时 c_N 处取值像与余边界取值像相等，精确比值 |Z||B_N,0|=|Z_0||B_N| 给统一上界。常数先于 m,N,rep。以上为真实 DualNO 的条件式归约，尚不证明实际 TWGrp、TypeI/N3、PhiCond、Coef、adExP 的供给。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读：Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CompactGroupRepDefinedOverFiniteExtension.lean e59a016bb4832f02e4d7d912cf87534207a1f6c7；相对 Development/AutomorphicArithmetic/AutomorphicVarieties，WeakShimuraTheory/EigenbasisLifts/IntModel.lean 15667dd898eb7dbec977449cde973800a4db20bd，PatchingModules/DeterminantPadicFree/LatInt.lean 1e80c6c6eb61a9282b9f05f303d7514fc6d8fa5e、LocallyConstantCocyclesFiniteOfPhi.lean fc158bd325fad86e18310fc313cabd7588fd1b74，PatchingModules/DegreeCountCohomology/CCount.lean e920bc3fdd0ced7b1a6e5a54b859d08db1f5d16a，TheoremsMuLinked/CyclicReductionCohomology 下 FinTwO.lean 216a53e396c0eea93416412ca045f3b536ab3ea5、FinZK.lean 5fd0c607ff3f51618c85df8cee9923813eed3594、DescendO.lean 17dd98c3bd4d35b63caf38b7b6002b5e89579dd6、DualNO.lean 8a492f0fdd04610ca0bb41e1fbf96e0ed90ffca2、PlKill.lean 58f57b9d5ebc6b9d03375e50aa300c2fa2f3a2b4、DualPair.lean 4f7093304e49fdcae02d0404e54314a92f9f6ea5、PolZCases.lean d1d3aa9ea6eb3be9e7585cb9fa79d73dd32b963b、TwistedCocycleApplyOne.lean 58cdf3d7dc01c54c4943795616a8a52f8afd7bd9。Krasner、Baire、稳定格的有限无挠模自由、商映射、像核公式直接引用；纸本文献精确编号、PadicAutomorphismUnique 稠密性与 So.coefOf 底层证明未独立验收。
- 静态质检：原8个编号章、294个文件内标签唯一、新增3个命题环境配对、新增4处 ref 存在、正文新增6251字符。I 条件归约保持，II/III/V 不扩张；IV 的 DualNO 条件式计数传递与必要有限性、整模型归约完成。下一必要切口 oneCntO/gwCntBare、arPres/presCnts、split/coc/trPsi/etOf 及实际 TWGrp；NumberSp4Alt/NumberU3U、VWin、TopG 尚未闭合。完整 XeLaTeX/Lean 内核重放、第211章反例隔离及专家复核尚未验收，不提交未验收 PDF/log，H 未无条件证明。


### v0.228 — 局部、全局对偶计数与 b1O 真实层组装（2026-11-25）

- 基线 b0d1e6d45c10948428ab928a72da104516eb5519；正文提交 9d684c923b66554eac311a84cf56ab8bd8b2c416。原地更新第548章与本台账，新增文件0、编号章0。
- prop:ordvan-finite-dual-pair-548：有限 l^k 扭量 Abel 群的对偶等基数及分离性由循环因子分解直接引用。R_m 上选择 tau 对 socle 中 pi^(m-1) 非零，任意非零元素可乘到该元，故乘积配对非退化；m=0 为零模，k=m+1。矩阵迹配对用单条目测试，指数二核上的共轭及 c 上的带负号转置作用保留圆分乘子，完整群协变性由两陪集得到。双侧非退化一般有限配对识别为真正扭曲对偶，不假定系数自由。
- prop:ordvan-local-dual-count-548：直接用局部有限性、Tate 对偶及局部 Euler 特征，保留 |B^1||H^0|=|M|、|Z^1|=|B^1||H^1|，得 |Z^1|=|M|^(1+d_v)|H^0(M')|。固定整角色差 a=chi(g0)-eps(g0) 非零，v_pi(a)=C，扭曲对偶不变量包含于乘 a 的核，基数 Q^min(C,m)≤Q^C。故 oneCntO 的常数先于 m；PsiCont 的严格上三角用 N1，同指标用圆分非平凡。UnrDev 用乘 l 的像核计数从特征 l 扩张到 l^m，非分歧余循环由惯性商生成元值决定，不假定乘 l 满射。
- prop:ordvan-gw-cocycle-count-548：实际 GreenbergWilesAt 等式含全局对偶 H^0、局部原 H^0 及无穷位固定子因子。对偶 H^0 至少1才可舍去；局部满 H^1 的正交条件为零，其他位可放松，真实对偶 Selmer 原像包含于 S'。乘 |B||B'|∏|B_v| 并代换像核公式，得 |Z||B'||M|^|S| A_inf≤|M||S'|∏|Lcal_v|。保留全实、奇素数、全部 l 位在 S、实际圆分角色下降及位群限制同构。直接引用经典 Greenberg–Wiles、Tate 对偶及局部 Euler 特征，不重证；精确纸本文献编号及归一化仍待最终独立核验。
- arPres/presCnts：四类位（l、St、none、some j）互不相交，P.v_not/v_inj/S_eq 给实际层位集；P.e 的紧到 Hausdorff 同构、分裂与 decSplit 给真实局部群及限制映射，固定局部次数和与实位复共轭。P.e_h 保证 none 的底层像恰为 D0；P.fr、P.tau 的实际见证使同一 some j 分解群含 ph、ta。CohP 的经典定理字段与 UnrLoc 在同一 a_N,p_N 上组装 Cnts。OneLevelO 对 q 类用满条件；ResidualRepOne 把每个 j 的同一局部对偶余边界见证送入 DualNO，固定 m 后取共同深层，接回既有指数消去，得到 Q^{m(nd+nq)+c1+c2+c0+sum Cv+sum Cj}。该条件推导不构造 TWPl/ArPl 或 Hecke 层。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 核读：相对 Development/AutomorphicArithmetic/AutomorphicVarieties，TheoremsMuLinked/CyclicReductionCohomology/OneCntO.lean b6b80d8ea3e776ade0ac09c1af0880e6aa9abf33、GwCntBare.lean 847116ab52749b5e77899d6064d94fa0b9b9e7bd、PresCnts.lean 288178d1d421241188648cb859e943f9e75d0a8e、LocCntBare.lean df52709ca4e3ce5eff1edb3e92ac061b7931bae4、LocCntCongr.lean e6d7d972dff85bcdc3144fa689b44545e4dbaf62、PairOLin.lean 9c6cc0220e900fd8cc31d6699a5456c8b3f04c32、DualZ.lean eeb3d1597a4deac721f559f159fb1056912eb33f、UnrDev.lean 141d18e726a79d5e7e106b52ef6dd83aab83674f、RedOne.lean 6518c3824f47dc87771fea91a44d699d71a41348、OneLevelO.lean 9ea72f5e2ce9566f6d5e4c61af3588b032ef40e7、ResidualRepOne.lean 1852ace01443ba49ce2d623ed33204afbe64140a、PsiCont.lean a9b13e30971df8d848b2b3278dc7a3c7b9fe79c1；TheoremsMuLinked/GaloisRepresentationTypes/OrdinaryHeckeAlgebraIntegral.lean 4bab84640d6a0f243eff0820e61e1b9a60599104；PatchingModules/DegreeCountCohomology/ArPres.lean 6bca56c0e51eeab2a6a96edb6170d66041ec40e2、ArPresAlt.lean 29de2965e808f57ea9467391e80dd5fda4c449cf；另 src/ReciprocityTheory/Hypotheses/GalCoh.lean a4e5044d290790dfc54db004228d49cd9fdb77e5。
- 静态质检：原8个编号章、297个文件内标签唯一、3个新命题环境配对、新增7处 ref 存在、正文新增7638字符。I 条件归约保持，II/III/V 不扩张；IV 的 b1O 局部、全局对偶及层组装条件归约完成。仍需真实 TWPl/ArPl、adExP、N1/N4/Eig、h0GO、SelTr、split/coc/trPsi/etOf 与 Hecke 层存在性，及 NumberSp4Alt/NumberU3U、VWin、TopG。整本 XeLaTeX、Lean 内核重放、第211章反例隔离、专家复核均未验收，不提交未验收 PDF/log，不声明 H 无条件成立。


### v0.229 — 权导数分离、Et 局部化、Split/Coc 清分母与 Count 主链（2026-11-25）

- 基线 fa28278c561cbb2164e741df4f272c86aee77f83；正文提交 d1b8274fa50b06e143b168dfc3e0425f52879dae。原地修改第548章及台账，新增文件0、编号章0。
- prop:ordvan-trpsi-uniform-548：普通迹关系微分及上三角对角乘积给谱矩等式；以插值多项式分离指定角色，得到 Delta_(v,i)^2 倍导数为零，取全部谱差平方乘积 c_psi，适用于任意目标模，无须在截断环中除谱差。
- prop:ordvan-etof-localize-548：有限权模的行列式技巧给专门化首一关系；CtrlH 仅在迹系数子代数使用，分解 T^k g(T) 后局部消去。P=ker x、I 为权纤维零化理想，在 P^2+I 的 O 饱和商中构造无挠导子；TrPsi 与 GenBy、有限生成和 Nakayama 得导子零。统一清分母后 cP⊆P^2+I，再以行列式技巧取 t=f(c)，x(t)≠0，tP⊆I。不得把 Et 误述为全 Hecke 模自由或环全局约化。
- Split：支持条件、有限模 Nakayama 和局部化特征泛函给 lambda0(w0)≠0。简单根 Hensel 及 Nq≡1 mod l^N、Sp.close 给 F_N=fEl(Nq,alpha)|F=fEl(1,al)≠0；谱差不必是单位。Sp.one 中 x_T(t)=x(t0)gF_N^(E+1)，lambda_N(v_N)=F_N lambda0(w0)；Sp.derOp 构造导子，q2op 利用 ta 底层为1 将辅助变量导数转成 e_ji^(E+1) 倍的迹导数。统一倍率 c_s=x(t0)^2 lambda0(w0)F^(3E+6)；实际 Sp.phi/der/kill/trans/lamW/close 的供给须另验，不假设层模自由。
- Coc：LiftSmul 取固定张成常数 c0，liftG 给 c0^(4n) 倍迹提升，polar 加反对合转置使倍率乘2，kill0/kill 与局部常值矩阵单位测试再乘 c0，locAt 各旗常数乘积，最终 c_c=2(prod_v c_v)c0^(4n+1)。z(g)=d_*([g])rho(g)^-1 保持普通余循环极化负号，与扭曲 DualNO 正号严格区分。liftG/GMA、locAt、lcDer 实际底层尚待审核。
- prop:ordvan-count-kernel-548：若固定权导子有非零迹 d，a=c_c c_psi c_s d，v=v_pi(a)，k=vD0+C+1、m=v+k、D0=D+nq。先定 m，再取 B1/Split 共同 N 与同一层；D0+1 个导子的线性组合经 Coc 落入迹像。权坐标用 TrPsi，辅助坐标用整系数群代数迹线性及 ta 底层为1，最后层满射提升 g0 并消去其他坐标。核包含于 (pi^kO)^(D0+1)，选代表单射，不要求线性映射经该商因子化。指数差 k(D0+1)-(mD0+C)=1，矛盾。接回 nmAbs 与 TOrdVan 的条件链，尚未验收 HypothesesH' 供给。
- 上游固定 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；相对 TheoremsMuLinked：OrdinaryHeckeAlgebraIntegral.lean 1b952bdcb2d27dbd4d0be7a2156cec4485defcea；GaloisRepresentationTypes/MapRingHomSingleMulPartialCharpoly.lean e6c1c6fdeb90d242db0de6badc9e5eb00bf8cf0c、TpSingle.lean 2fe275d754202bcc28a9446305e6437875bca49f、DerAdjoin.lean fe40f96602595666917a83ce120b5dd564934648、Imports.lean a0c855e528517b8c22433a7a618066b916c7c1d0、LiftSmul.lean 787040f63cd0e4377b9c714ec2beda04b148250a、OrdVan.lean 1c10a1c8214bdd4bc56585f433a0e35f91cc20c0；SpectralEigenvalues/EigChp.lean 5254ab13d1dc0b73d902997526f8b7e421271677、Lam0.lean 5aab39aeca80abdb5be5895f12b861bbca66ec3c、FElMap.lean 2a118e3b596428b2f7097028fc23f8ec54aec7fe、GenAll.lean fc22f1aa0094de1d3b2b08f0aa6828d200e84822、RepSingle.lean 027cac38161fbd333c1c91d934eec523967d2b9b；DualModuleCocycles/Kill0.lean e35eb8da7cb94edfc1677413722d528d95cdee1a、ZOf.lean 1318f892884c3904184c5f4d40a179ea3f90431a、Polar.lean 142884cd9af410352d33a216ac69ffd90b6214f0、TrRep.lean 8e198ce4c54f957d363ae745e2f8abdab3cb75db、LcMat.lean 9269d2591d98d4a31a06e114eacd81caf902bcbf、Imports.lean b5b8753a8ddafd33be49dfcd99211e59b27c2ea6、LiftSurj.lean 97c73cb28229746869250e47fcd6952fb1204e88、DualMFst.lean a9735a409ec90724c23ef4e0f20354cc225b2000；另 ModularityArgument/ThresholdArguments/DenseThresholdCases/TOrdVan.lean 62344a2c95c533cc4e219a5900f881e9bde8af46。
- 静态质检：原8个编号章、300个文件内标签唯一、新增3个命题环境配对、新增1处 ref 已定义、正文新增8831字符。I 条件归约保持，II/III/V 未推进；IV 的 TrPsi、EtOf、Count 条件推导及 Split/Coc 清分母已重构。优先剩余：真实 liftG/locAt、Sp.der/phi/kill/trans/lamW/close、nmAbs、THidaX/TCoreO 及 TWPl/ArPl、adExP/实际 Hecke 层、NumberSp4Alt/NumberU3U/VWin/TopG。整本 XeLaTeX、Lean 内核重放、纸本文献精确编号、第211章反例隔离及独立专家复核尚未验收，不推送未经编译验证的 PDF/log，不声明 H 无条件成立。


### v0.230 — GMA 清分母、局部旗与投射模导子（2026-11-25）

- 基线 9be85553f04edcddac135bc60c2e968ccddc83c2；正文提交 4451918b8e7bb212c78feae0373df8659be7fdce。原地更新第548章与台账，新增文件0、编号章0。
- prop:ordvan-gma-lift-548：给定迹 GMA 商与剩余无重数结构，通过矩阵单位张成测试使专门化表示下降；正交幂等元的单位对角条目组装 Q，证明固定基对角化，不以正特征迹决定秩。选角块 p_i,q_i，gamma_i=τ(q_i p_i)，beta=prod gamma_i，q'_i=q_i prod_{k≠i}gamma_k；sum q'_i p_i=beta。s(a)_ij=τ(p_i a q'_j) 满足 s(a)s(b)=beta s(ab)，tr s(a)=beta τ(a)，x(s(a))=b0 rho(a)，b0=c0^(2n)。d_E=b0(δs−δbeta rho) 的乘法、系数及迹律均不除以 b0，迹倍率 b0²=c0^(4n)。共轭回原基并拉回群代数。真实 f_gma/d_corner/CH 商入口仍需独立核验，不宣称任意伪表示均可提升。
- prop:ordvan-flag-clear-548：双数部分有序普通乘积为零，固定谱部分多项式 K_i，组装 S',T' 后 S'T' 对角、S'R(g)T' 上三角且对角为角色乘 S'T' 的对角。底层 S,T 上三角且 ST=diag(Delta_i²)；d=prod Delta_i²，E0=diag(prod_{j≠i}Delta_j²)，A=TE0、B=E0S 给 AS=TB=dI。仅在整域分式域证明后降回整环，不在目标截断模除法。取 Y=−d T1 B，利用 d²D−[r,Y]=A M_g B−A L B r 的明确矩阵恒等式，得上三角及对角 d² a_i(g)。故 locAt 可取固定 c_v=d²；右乘逆矩阵及共轭回原旗基，保留惯性对角零。实际 Pair.Ord/I 与惯性角色固定仍为输入。
- prop:ordvan-projective-der-548：投射模的自由模分裂给 Φ(m)=sum λ(m_j)ell(a_j(m))，满足带导子的半线性律；K=(ker theta)M，λ(K)=0，且 Φ(taK)=0 对 a∈ker x。定义 ∂(a)=Φ((a−x(a))t²v)，二阶差项因两次清分母消去，得真正导子、坐标值与杀零性质。GenAll 以权坐标导子及辅助有限循环群加法角色构造 ell；m≤N≤A.a_j 保证目标模可定义。A.proj 是真实群代数上的投射性，不可降为 O/B 投射替代。
- Msp/kill/lamW/trans：分裂代数在 ker x 商中每个 U 满足专门化根多项式，谱差积 g(U) 杀全部变量偏差，故杀专门化零的任意多项式；不假定分裂代数在截断环分解。TwoMaps、Et 与 beta 满射将控制传入谱模；λ_V=(epsilon tensor λ0)ψ，v0=φ(1 tensor w0)，其值 f(alpha)λ0(w0)。层迹满射且核为辅助变量作用像之和，tr^{-1}(IV)=IM1+ker tr，故传回增广理想控制。Sp.close 复用 PL/ph 矩阵比较；与上一轮 Split 倍率、OpRelX、q2op 及 Count 接回。实际 TwoMaps/A.proj/OpRelX 的几何供给仍未独立验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 TheoremsMuLinked，DualModuleCocycles/ConjHom.lean e6405d3937a4f4d30cb26bb4c09da709506e3657、BarOne.lean f5ff6a43b8cd1783a840c56a70b36f1523a67a27、LiftConj.lean 394ef3f321e8467db796ebb2abfabd3898b473f6、LiftOfS.lean 6fe1ce1c213af57df3bd86d12130999be43e3d1f、TrSingle.lean b0d3fcbb699e8f7a0400254e16fdae2526be706a、IdemDiag.lean 9b102b0d18f30b3cd68999ee6cef85fba4785203、FlagCUpMul.lean b4011b8473bb4a5fc1cb20867244b80351add16d、FlagAEntry.lean 5145e5cbf29359c96dc5863d7a3cb5e136624a6b；SpectralEigenvalues/ImportsTer.lean 5e008e0df77c3784ee6b74cf1841e4542328a64a、ImportsFurther.lean c659031fdbaf3445aec5ef2f54434ab572021005、LamW.lean 4116de4203a37ddd9aac157f9ea06dd817fc737c、PlNormal.lean b1c657eeeb479879c45d5fc4d28bf3792bc7039b、ImportsAlt.lean 5d290590b04abd08e3d3a539140e794c3c6b60c9、ImportsMore.lean 1ef055699881b6aef101f507a0d236324ad283d4、Msp.lean c8ce47f4ca1542e36c603968522997c17d251b89。
- 静态质检：原8个编号章，303个文件内标签唯一，3个新增命题环境配对，2处新增 ref 已定义，正文新增7584字符。I 保持条件归约，II/III/V 未推进；IV 的 GMA 后清分母、局部旗、投射模导子与层控制代数链已重构。优先切口 f_gma/d_corner、lcDer、TwoMaps/A.proj/OpRelX、TCoreO/THidaX/nmAbs、TWPl/ArPl 真实供给，随后 NumberSp4Alt/NumberU3U/VWin/TopG。整本 XeLaTeX、Lean 内核重放、纸本文献精确编号、第211章反例隔离及独立专家复核未验收；不提交未经验证的 PDF/log，不声明 H 无条件成立。


### v0.231 — Cayley–Hamilton 角块、模幂连续性、PL 消去及 OrdVan2Alt 真实前件（2026-11-25）

- 基线 16f0f416a74f96fbc66404d47f15ed9f3dec2bf0；正文提交 78f6420b9c96c4865a4ad57a7e70ccd9cf273ff3。原地更新第548章及台账，新增文件0、编号章0。
- prop:ordvan-gma-entry-548：实际乘法行列式律具有任意系数基变换的 CH 性质时，首一关系给整性与单位判别；剩余满射至 k^n 识别 Jacobson 根基。只在有限交换子代数 A[a] 使用完备性：根基交的单位逆由整性降入子代数，模极大理想根基幂零，先多项式修正再用 Hensel 提升幂等元；补角逐次提升并用根基内幂等元为零保证正交完备。P(TU)=P(T)P(U) 的二元系数比较给幂等元行列式秩，剩余根1重数为1；角块自然次数一律线性，平方零系数基变换的 CH 关系给 eae=tr(ea)e。不使用普通矩阵 CH 替代广义行列式律，不假定 E 有限或无挠。chQuot 通用 CH 理想与实际 IsCO、f_chars 对应仍待独立验收；角色独立性直接引用 Dedekind。
- prop:ordvan-der-continuity-548：x 为局部同态，Leibniz 展开给 δ(m_R^(m+1))⊆m_O^m X，目标模 m 上导子杀 m+1 阶，原迹逐模幂局部常值传递至导子；接回矩阵单位测试与 Coc。不能把导子对同阶模幂的连续性当成当然。
- prop:ordvan-pl-unipotent-548：剩余特征多项式 (T−1)^n 给幂 l^n 后剩余单位；几何级数因子模 π 为 lI=0，每取 l 次幂提高至少一阶，故 M^(l^(n+m))≡1 mod π^m。对开正规 H 全部共轭同一指数，固定模幂表示核的全群正规核属于 PL 定义的指标族，所有模幂分离给原表示杀 PL。Pl.H_eq 与 Pair.red 供应剩余幺幂条件，不要求剩余原矩阵对角。补足 v0.227/229 的原表示 PL 输入，ArPl 层存在性仍待核验。
- nmAbs/OrdVan2Alt：自对偶稳定格与普通稳定格不同，需 P、P^-1 整；ModelSmall 的有限扩张包含原点整系数 c2、局部旗基及逆、缩放见证与谱根。剩余记录、N4、DetQ 随同一系数塔和惯性群识别搬运。双数表示 (1+εz0)rho0 经局部共轭修正保留旗、惯性对角及极化；普遍性质给 f=x'+εδ，迹导数等于 tr(z0 rho0)。Count 的迹零经非零缩放与共轭回原表示，迹正交给群代数导子下降为全矩阵导子，直接引用中心单代数内导子定理得到原余边界。selfDual/Midpoint、OrdInt/coPt、DualRep/PairOfRep、residPush/n4 的实际供给仍需核验。
- THidaX/TCoreO/THasOp：明确当前主链入口是 HypothesesH'，而不是早期 HypothesesH。THidaX 同一 J 同时具点消失与 LevelIdealCondition；HidaLevelX.s3/s4 的 umod_abs、levelUR2ModPack_alt、basePack、ctrlMu_of_arith_weight 等给基底模及真实辅助层投射性、权变量 D=n[L+:Q] 与 hctrl。THasOp 真实 TWPl 层的 hb、locDataT_alt、opOfX_alt、opTransportX 保持 ph/ta/Nq 对应，E=2n! 固定。TCoreO 同一 b,T,Pl,J 下组装 GenBy、Et、HasOp、b1O、Count，hgamma 将惯性权导数传给 Count。核对调用和输出不等于已经证明几何供给；ArPl、umod_abs、opOfX_alt、locDataT_alt 与 HypothesesH' 的文献/几何义务仍未独立验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 AutomorphicVarieties：CommutativeAlgebraHeight/FgChi.lean 8a76a916750a6f77bdcf54d34f4942288e683e95、DCorner.lean 7b0a53dad70ab282baabaa5d536ee8db8c455847、DLiftIdem.lean 5fd8cae333d57a152742506edba6bf6707e7db59、DIdemRank.lean 4aa7ab209ddc9cebb3ad30538ee7575a2efc54b2、DUnit.lean 98cca30498e5502cea8a276e4321923c39603ec1；TheoremsMuLinked/GaloisRepresentationTypes/OrdVan.lean 1c10a1c8214bdd4bc56585f433a0e35f91cc20c0、HidaX.lean ddce3ee29bdb75678132e6e86ad094586412ecf7；TheoremsMuLinked/OrdVan2.lean 35015cd8150cb9bacbee734c6d1516efe2c43383、DualModuleCocycles/DerPow.lean 51764a1748aabc4dd2b416438ef2d068d4ae71c5、NormsAndPolarizations/TrZero.lean 53c46928436976ba7c16779eb111491582a211e7、DerOf.lean 3c92a3584681562f23ef23057cd606d9a1bf9aa9、PairDual.lean 5539b58ad1f6e70d7713d2a96e838255c5119dfa、ModelSmall.lean 86449d119f5af442afc716e34bb388b2faa186a3、SelfDual.lean 02fe178a7f264e806c48ad716c3d04a39d8b5691；ModularityArgument/ThresholdArguments/DenseThresholdCases/TCoreO.lean 5f44dfada0d4a47cbddec7b50faf49bbc60bb6c7、THidaX.lean 30ae3a0a3dbbb2268eced69477d9f0d510730e72、THasOp.lean 824f0d3f8a5172710642beb40179bf3bfd885b65、HidaLevelX.lean 12a1031d202aa116d87dc82213ad0a4376e5471a、TOrdVan.lean 62344a2c95c533cc4e219a5900f881e9bde8af46。
- 静态质检：原8个编号章，306个文件内标签唯一，3个新增命题环境配对，4处新增 ref 已定义，正文新增7814字符。I 既有条件归约保持，II/III/V 未推进；IV 的 GMA 入口、连续性、PL 消去及 OrdVan2Alt 条件调用链进一步重构。优先转入真实 ArPl/TWPl、umod_abs/opOfX、Midpoint/OrdInt、TCoreOf/NumberSp4Alt/NumberU3U/VWin，避免再扩张已核对的代数旁支。整本 XeLaTeX、完整 Lean 内核重放、纸本文献精确编号、第211章反例隔离及独立专家复核未验收，不提交未经验证 PDF/log，不声明 H 无条件成立。


### v0.232 — ArPl/TWPl 真实辅助层、Frattini 共尾性与自对偶中点（2026-11-25）

- 基线 96d6fa97233bd41353e775815bd44f16f2489a02；正文提交 3fd9c028b54e6fafeea356eb6b530103490c1ebe。原地修改第548章和台账，新增文件0、编号章0。
- prop:ordvan-frattini-cofinal-548：W0=H，下一层取所有连续 F_l 角色核交，PhiCond 使开、共轭置换使正规。W_i 属于 PL 定义的指标族；对含 PL 的开正规 V，紧性与有限交得 H 的每个元素某 l 幂落入 V，故 H 在 Γ/V 中的像为有限 l 群。非平凡有限 l 群的 F_l 商拉回迫使 W_i 的有限商像严格下降，最终 W_i⊆V。仅要求对固定 V 的 eventually，不要求统一层号。PhiGS/PhiDec 直接引用 Shapiro 和实际有限系数 H^1 有限性，不再重证。
- StarSingle.hEx：H 为 CM 指数二核、全部剩余角色核及模 l 圆分核的交，开性明确；外陪集通过剩余极化行列式比较 (t−1)^n 与共轭逆元的乘积，得共轭角色仍为1。H_ε 是模 l，sg_mem 是整圆分值1，严格区分。
- ArPl/ChebOne/ChebFam：先提升指定 sg_j 至绝对群，U_N=ρ^{-1}(W_N)∩ker(ε mod l^N)。定性无条件 Chebotarev 在目标 g_j^{-1} 的有限商共轭类选位，通过选择估值延拓实现指定元素；次数≥2 素理想密度零，排除 CM 共轭差的素因子、旧位与同层已选位，绝对次数一保证素剩余域，排除共轭差保证 CM 分裂。σ_j g_j∈U_N，算术 Frobenius 的圆分值给 Nq≡1 mod l^N；ph 取 σ_j^{-1} 的层像，正规性给 p_N(ph)sg_j^{-1}∈W_N。无需跨层位互异，q=0 为空族。只引用无条件密度，严禁引入依赖 GRH 的有效误差估计。
- prop:ordvan-tame-kernel-bound-548：扩大分歧集得到自然满射 p_N，核由新位惯性闭正规生成；分裂与同位共轭保证实际惯性识别。PL 指标有限商中 H_N 的像为 l 群，故惯性最大 pro-l 商的核落在 PL。新位不在 l 上，驯惯性最大 pro-l 商为 Z_l，选择 τ 的生成元提升，得到 ker p_N⊆闭包(normalClosure ta ∨ PL)。对 H_N 连续 F_l 角色用正规核证明杀 PL，评价 q×[Γ:H] 个陪集代表共轭 ta；评价核恰为 H 连续角色拉回（紧到 Hausdorff 商下降）。像核计数得 hb=|Hom_cont(H,F_l)| l^{q[Γ:H]}，与 N 无关。tame 的源符号为 ta^{-Nq} ph^{-1} ta ph∈PL；CohP.tame 提供真实局部群结构。
- LevUp 构造 S_N，η、ε、c 及固定局部映射由同一商传递，TWPl.e 为恒等，e_h 为商相容；同一 w,v,B,σ^{-1},τ 供给所有 TWPl 字段。H_eq、fin0、finN、phiV、phiU、ph_lim、ph_H、ta_ker、tame、ker_le 均接回已有 PL 消去与 b1O/DualNO，ArPl/TWPl 群论和选位链在 CohP、HidaSetting、Resid、sg 前件下完成重构。RegDet 产生 sg、实际 CohP.tame 的文献编号与群识别仍须核验。
- Midpoint：有限扩张 DVR 上清分母后直接引用 Smith 正规形，P=U diag(d_i)V；取 e_i²=d_i、E=diag(e_i)、Q=V^{-1}E^{-1}。P'=E^{-1}(V^{-t}U)E 对称或反对称，转置成对条目范数相同、乘积为原整矩阵条目乘积，故 P' 与逆均整；B=VgV^{-1} 及 E²BE^{-2} 均整，逐条目平方范数给 EBE^{-1} 整。selfDual 从普通稳定格与极化单位乘子供应 PgP^{-1} 整。有限平方根扩张，不假定原估值可二等分。OrdInt/coPt/DualRep/PairOfRep 实际供给仍待核验。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 AutomorphicVarieties：PatchingModules/AutomorphicDetection/ArPl.lean f7be0faafd899c9e736a2143905751cd9514e564；PatchingModules/TaylorWilesObstructionBound.lean 485e1af5d279f6d6666bb951aed9967eb6b84164；PatchingModules/ChebotarevFamilies/FrSNormal.lean 481bfd5a3cabdec175cf7cb39d5a7410e840301e、ChebFam.lean bc4047181c4a85d4973d5e4a83c8daf2b4f36464、HomBound.lean 31a9ca3b912e55cbeeb690be24e7fd4aba481049、PLNormal.lean 1ce493fd95bd2255e86887b2cb284cef4d84cbef、LevUp.lean b122b9b9e56636f67b3d0943fce28de5c20fa672、PhiGS.lean f97b3c3023e651ae20fc6bfbd7ecb351ab8a57eb、ChebOne.lean f7fc5732fe20bcd17dff1499ef8ed4390d65a598、ProkerPL.lean 7b009b92b04a0c53862df9ea3dd7c3904e9b5570、PhiDec.lean c9f63e3627e1e3826eb69e022bf2c82a3eba6f88、StarSingle.lean 593e59f36a0f7e7a32f1f1345cc42f4bd268e301；TheoremsMuLinked/NormsAndPolarizations/Midpoint.lean fac3c4abeca0b60c5a5430f2396d92934c307ccf。
- 静态质检：原8个编号章，308个文件内标签唯一，新增2个命题环境配对，4处新增 ref 已定义，正文新增7532字符。I 保持条件归约，II/III/V 未推进；IV 的实际辅助层群论/选位与中点整模型条件重构完成。优先转入 umod_abs/opOfX_alt/locDataT_alt、OrdInt/coPt、TCoreOf、NumberSp4Alt/NumberU3U/VWin/TopG，不再扩张已核对的 Frattini 或代数计数旁支。整本 XeLaTeX、完整 Lean 内核重放、纸本文献精确编号、第211章反例隔离与独立专家复核未验收，不提交未经验证的 PDF/log，不声明 H 无条件成立。


### v0.233 — 真实 Hecke 投射、局部幂零关系与 TCoreOf 接口（2026-11-25）

- 基线 51d6831cb7bab0d555fb5c4c9da6ecabfd8d4a67；正文提交 3ab8e7aef2fe663f567824a7e74c3a8e56b82681。原地更新第548章与台账，新增文件0、编号章0。
- prop:ordvan-higman-norm-548：Higman 相对迹分裂给群环投射；自由群环上的范数像与增广理想核关系经直和因子传递，交换有限群的生成元差生成增广理想。无需除群阶。OrdProj.ordProj_phi 由 neat 轨道特征函数平移和为1、普通投影与共同阶乘幂逼近构造相对迹恒等式，Krull 分离给精确等式；ordFree 给底层自由性。PiBasic 由有向细层、共轭平移及相交相容得到 M^K=M_K；level faithfulness 给真实商同构，locIdem 的群环线性分裂使局部化普通模投射。ordStruct/ordFree/neat 等具体几何前件未独立验收。
- umod_abs：LevelUR2ActEx 通过 IsJ 逐层作用及 level_change_compat_rank_two_of_dense_weight、普遍性质唯一性粘合同一 R 作用；VLPiPts 取非零普通基坐标，DenseWt、spec 基独立性给非零算术专门化，真实自守分块与 isoRefine/isoPick 给逐向量分离及实际 WOT、行列式相容。不得从逐层存在性推出兼容或以逐向量分离断言全环约化。spec、partAct0_alt、core_eigen_of_weight_char_hecke_level 及 WOT 供给仍待核验。
- TLocDataT：归一化主级数角色 ψ_i(t)=Q^{i ord(t)}χ(mulSingle_i(t))|t|^{(n−1)/2} 与 algNorm 的反向半权扭乘抵消，几何 Frobenius 对应 Artin 均匀化元赋值1，惯性赋值0。α_i=Q^i χ(x_i)，β_i=χ(δ_i)。好谱给 unlinked/Gd；spherical 亦给 Gd 但第二矩阵关系只在好谱时使用。wdChar 的惯性核上特征多项式为 (T−1)^n 蕴含表示为1是实际额外条件，不从特征多项式直接推出。recTExists/extraV/artinEl、jqEmbed、wdChar/rel_of_chars 保留必要入口。
- prop:ordvan-hecke-nilpotence-548：U_i−α_i 的 b 次幂为0，坏谱时差值为两幂零元线性组合，2b 次幂为0故 f_Q^{2b}=0；好谱时逐因式多项式整除 (X−α_k)|(X−U_k)^{e+1}（e+1≥b），矩阵代入将整商置左，不交换惯性矩阵。NilKill 的 b=n! 来自 GeometricLemma、BernsteinZelevinskyFiniteness 与 jqLine，thetaFin 使有限阶复惯性算子半单。relOfX 逐共同广义谱测试、半线性映射、多项式相容及实际点分离将好坏谱统一为 fEl^{2n!} 乘迹关系，E=2n! 固定，无整环约化假设。SymOfVieta 第一关系、jqLine/absNil 具体供给未独立验收。
- OpOpOf：Q_j 为 O 单位，a_j=v_l(Q_j−1)≥N，实际 Δ=prod Z/l^{a_j}，生成元作用 1+y；trOf 群范数由投射性给 tr 满射且 ker tr=sum yM1。LevTwoOf 经 eM 球形不变量同构、双陪集算子、hkHypOf/twoMul/multiTwo 供给 TwoMaps，分裂多项式与 β_pair/map/comap 相容。实际 hkHypOf/twoMul/SymOfVieta/thEx/trOf 恒等式仍待核验，不将其标为完成。
- OrdInt 直接引用有限扩张 DVR 上 Iwasawa 分解，kw 上三角、w'=k^{-1} 整可逆，上三角共轭保留两套旗及对角，Y 不变。TCoreOf：Burnside 给矩阵张成；regDet 依赖 PhiAll、hN.n3/irr 与圆分非平凡；polNorm 减 dX0 后局部见证 Xv−X0 保持旗，惯性表示为1保留消去，i=j 的非扭曲角色等式由 epsDec 排除、i≠j 由 hN.free 排除，OrdVan2Alt 再由 hext 回全群。尚需核对 polNorm/hext 及 regDet 的实际探测族供给。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 AutomorphicVarieties：HeckeAlgebras/OrdinaryHeckeCharacters/PiBasic.lean fcfcb00364df43b0b2bc5dd311622796fe5ed774、OrdProj.lean 083251cfe145b2ba7def20febeab4e41d3401c7a；ModularityArgument/ThresholdArguments/DenseThresholdCases/HidaLevelX.lean 12a1031d202aa116d87dc82213ad0a4376e5471a、OpOpOf.lean 6ed49cf84b6238ef1dd7c59235bc7f80c2083cb4、TLocDataT.lean d0a2a0900eabbad2ff74928682e76ff659386fbd、LevTwoOf.lean e58bc0b14545ac6c0808a2e6643e2d20d33100d4、ReductionOfPolynomialElementPow.lean 0672605f7979ee0f93903472123332853f0744ef、TCoreOf.lean 118ed364d436cd0e7153e12f6430487eba9fcd39、OpRelOf.lean 4dd84166b2dcc4fd6643add70eabad62579599c8、VLPiPts.lean 5f544c5faf6f71b3597e0ecfaa3161e909f8be4c、LevelUR2ActEx.lean 56eddb426f0d16af8c1c5e62273e7a34647e5f1b；TheoremsMuLinked/NormsAndPolarizations/OrdInt.lean 55a059a5f055e62b906b357517e4899541bdad9e；TheoremsMuLinked/NilpotentHeckeOperators/NilKill.lean 35994f1cd211ca3e62fbec228b7ed5b2c493de3e、PowRel.lean 70f0f29959e0287a8f38bd964c1f32df66a5ad35、FNil.lean 12d21c15a39cfe7c8afe0cf77a7dedc2239687ad；另 ModularityArgument/AutomorphyLifting/SubquotientSupport/ReductionOfPolynomialElementPow.lean 9429f937ef8a236d49670ccb5f06baad73a2a3dc。
- 静态质检：原8个编号章，310个文件内标签唯一，2个新增命题环境配对，1处新增 ref 已定义，正文新增8015字符。I 保持既有条件归约，II/III/V 未推进；IV 的真实 Hecke 层投射、点分离、局部幂零控制及 TCoreOf 接口重构。下一步集中 polNorm/hext、regDet 探测族与 NumberSp4Alt/NumberU3U/VWin，保留未验收的几何前件，不再扩张有限群范数或幂零代数。整本 XeLaTeX、Lean 内核重放、纸本文献精确编号、第211章反例隔离及独立专家复核未验收；不推送未经验证的 PDF/log，不声明 GRH 已证。


### v0.234 — 极化全群回收、独立谱计数与 VWin 调用边界（2026-11-25）

- 基线 d3f80919c77932be76f50afc94530bae790b9d51；正文提交 cd6d059484afa61e99b3fb828a0224677fa5272b；复核修正 4998f9857eae686e97e9995e89d4fd3f270d98ff。原地更新第548章与台账，新增文件0、编号章0。
- prop:ordvan-polnorm-return-548：c²=1，R(c)z(c)=−z(c)，X0=−z(c)/2，w=z−dX0 满足 w(c)=0、w(cgc⁻¹)=R(c)w(g)；若指数二核上 w=dY，则 R(c)Y 同为核上见证，取 Y*=(Y+R(c)Y)/2，c 上亦成立，回全群 z=d(X0+Y*)。特征零域中平均，不在截断整模除2。ThFinal.core_alt_bis 实际由 TOrdVan 与 PhiAll 合成，再经 AdLOf/locPrints 得伴随提升。真实算术与 Hecke 前件仍须供应。
- RegDet 实际 G'=ker(ε|Γ0)，有限维连续扭曲余循环空间的对偶中选有限迹泛函生成子族，去重给 sg_j；hN.n3 仅给正规可分谱族在 G' 内稠密，k=1 连续性传递至 G'，TypeI 是 G' 上不可约，ε 非平凡由 DetGCentral 回收。与既有 prop:ordvan-regdet-finite-548 对接，不重复有限维证明。q,sg_j 先于 m,N 固定，ArPl 的真实输入由此给出；不从一般不可约性推出 hN.n3。
- CountKAlt/CountPAlt：全体允许位 Satake 系统作为标签而非单一迹，cardK/cardP 给 c(M(H+1))^A，conjK/conjP、纯性、intK/intP' 和 LevelKN/PN 供应数据；半单表示由定性 Chebotarev 与 Brauer–Nesbitt 判别。有限系统先于 l、ι 选定。实际自守谱计数及整性等文献前件尚未独立验收。
- prop:vwin-quadratic-class-count-548：代数闭特征零域上自扭角色对应 End(r) 的独立特征向量，至多 n² 个；n²+1 个不同二次角色中取无自扭者，以指数二 Clifford 理论给不可约限制；同一不可约限制的延拓至多两个，布尔位区分。RootSum 逐重数取 f∈{1,2} 次根，每谱至多 2^n 个提升；先固定 n²+2 个判别式两两互素二次域，避开 p 的至多一个，得 2^{n+1} sum D_i 标签。纯性、加权整性及逆谱经幂关系传递；C_Q=2^{n+1}(n²+1)sum c_i、A_Q=sum A_i，依赖固定秩和域族，不依赖 p,l。保留 AdmResNAlt 与实际 Frobenius 幂相容。
- prop:vwin-congruence-product-548：有限非零代数整数因子在 Aut(C) 下带指标置换，乘积为非零有理整数，复对数界及任意 l 进单射子积界；不可重复使用同一标签。ι 是域同构非等距映射。NumberSp4Alt：e≥2,p≥5，x=p^{(e+1)/2},y=p^e；实际纯性迹界 (3√p+1)x≤7y/2，E4=p^{e+1}z1+p^ez2+pz3+1，主项 py 大于其余及迹的 9y/2+p+1；差非零、模≤p^{2(e+1)}。指标 D.S×(Z/k)^× 同时对三个单位根取幂，得 log|N4|≤c2^{A+1}φ(k)(M(e+1))^{A+1}log p，l 进子积界。AfStmt 明确 σ 满足 IsFrob B p σ（算术 Frobenius）；通过 hfr 的逆元谱等式识别 D.β.sum，复核修正前文几何措辞。l≠2,p；admissible 转换、LevelPN/AdmRes 保留。
- NumberU3U_s：不可约三维类圆分逆扭权 (e−1,−1,−e−1)，另一 Adm2B 类为 Res W⊕1，W 权(e,−e)，剩余次数 h≤2，迹由幂相容。D1,D2 不交并，Y=N(e+1)，d=|disc K|，|D.S|≤(c1+c2 d^{A2})Y^{A1+A2}。q=p^h≥7，E3=q^{−e}z+1+q^ez^{−1}，乘 q^e 后前三项模≤4u+1<u²，u=q^e，故非零且模≤2u²；保留 q^et 的整性，不能假定 t 整。轨道×标签乘积得 log|N3|≤5(c1+c2 d^{A2})|Orb|Y^{A1+A2+1}log p，l≠p 时清分母为单位，按轨道内单射给子积界。NewAdmAlt、Adm2A→Adm2B 及实际自守输入仍须验收。
- 纠正主链串联误读：NumberSp4Alt/NumberU3U_s 是独立谱计数输入，不是 OrdVan2Alt 的直接结论；后者经 core_alt_bis、伴随提升、LinkedUnlE 等进入刚性与 Count。WindowBoundOfLiteratureLevel 由 HypothesesH' 供应 LemmaK、ends0、CountII/III、LinkedUnlE 的 CountI/V，HVCore.of_four_alt 用 Poitou–Tate、局部有限/对偶、Ferrero–Washington、ThmBab、ThmBcFree 与 CountZ，经 PointHV→ThmHV→JointWin 401→VWin。PublishedHypothesesFromPatching 从 LiteratureRankNHypothesis 与 DescWeak 组装 HypothesesH'，不能把记录构造视为文献假设无条件已证。复用第547–548章已有窗口不等式。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 AutomorphicVarieties：TheoremsMuLinked/CharacteristicPolynomials/PolNorm.lean d76446c1915f753be883d53179c2efeeb66928a1；TheoremsMuLinked/GaloisRepresentationTypes/RegDet.lean ec11b5520764aba76f59a564cfadfb95120fabf7；ModularityArgument/ThresholdArguments/DenseThresholdCases/ThFinal.lean 9fe53935d841b9439d38f29fdc844a48ed70d876、VWLevel.lean 6e8dfa077c8599bb6f3707c5d656b885f34a60c7、VWinNumN.lean 3f28b91605976686fc854f34e16683ef2d700768、KeepNumU.lean a6575d1cde8b7fa3d393f739d9b9f0e3e7b22ba7、FrobeniusTraceCountBoundOfCmEigensystemCount.lean 1d11880bc0e56eae0a673f4ddc6a7da9a05a7f40、AfStmt.lean b5ca90f9845043a853d591b511ebf8b997393f7c、WindowBoundOfLiteratureLevel.lean 01c499108485b16d33791a9e46fbb1e2af865522、LinkedUnlE.lean 01ff1f8cd56f56488e044a35443a8eda3d5d0e3e、HVCore.lean f4b900eb48df14f16eea03d08b7d9ef077f3d4a1、PublishedHypothesesFromPatching.lean 8a57b35c343ed717c225b04710c835f102deaa3b；HeightAndVanishing/JointWinOfCounts.lean 2f86e49421d870aa158af11ad1388da80b5d70d1；GaloisLibrary/CrystallineBaseChange/RootSum.lean 0cb90ec15a2bb7fc772c889eae84e72fa2a5c7a8、GaloisLibrary/CongNum.lean c7c723c35b3691738c6349e8083e8e7f32282673；BuildingsResidueChars/EisensteinTraceDifferenceLogBound.lean 8a55cbfdf728181e437f826fca2927d454bcc096、FrobeniusTraceNormNonzeroLogBound.lean f668c92985c3f460cc8d179e2da941b24d19dfa4。
- 静态质检：原8个编号章，313个文件内标签唯一，新增3个命题环境配对，3处新增 ref 已定义，正文净增8567字符（含复核修正）。I 保持条件归约，II/III/V 未闭合；IV 的全群回收及独立谱范数主链重构，VWin 组合入口核对。下一步优先从最终入口审查 LiteratureRankNHypothesis、Row0b/RecTExists、TopG 与 Theta/LinkDIVt 的剩余依赖，停止重复代数范数旁支；此前未验收的真实几何供给保留。整本 XeLaTeX、Lean 内核重放、精确纸本文献编号、第211章反例隔离及独立专家复核仍未验收，不推送未经验证 PDF/log，不声明 GRH 已证。


### v0.235 — TopG 统一选择、真实整除桥与最终几何入口（2026-11-25）

- 基线 6f464e6325444f182ae8e45b0e7ea8f4873d2e2f；正文提交 2d32809cd15668c643a448af19d9b6efc9d17101；量词及 LaTeX 标识符复核 2c8af7ee39d51fff59c8516601cbb9637793c841。只更新既有第548章及台账，新增文件0、编号章0。
- 最终入口 MainConclusion.everyCharacter_of_row 同时调用 vwin_of_row(h) 与 OpenLiteratureStatements=<h,recTExists,h>；真实 h 来自 RowSrc 的 GeoOne/TLiftK。三字段记录不是所有文献假设的独立清单，形式无参数不能替代实际公理依赖及数学核验。
- prop:topg-common-transport-548：Closed 是统一运输门槛的最终性质，不是拓扑闭集；epsilon_* 取有限最小值，K 为 TransportedAlt 各坐标及列表函数逐点最大，FamP.Large 单调。源 Large 第二字段为 True，不凭空补条件。固定 epsilon 后先选合并 K，再以 DesignExists 取得同一 F,CH、ChosenE、TuSize、DGamSize；禁止把逐族门槛替代统一量词。topDesWin 的九项输入按实际前件顺序给 DIVinN、LinkDIVt、Mu、ChainTied；e_D,e_L 不要求正，实际 Cabs=2,C0=3,eD=2,eL=0。运输门槛与 ChainTied 的实数 K 不同类型。
- prop:topg-divinn-budget-548：VVle 同时供应有限长度及非负部分和界，单调收敛给可和性与 sqrt b 上界；不能从 toNat 实数长度倒推有限。固定 epsilon 的 log²x=o(x^epsilon)，y=x^epsilon、B0=fmby、b≤B0、y≥1，将 LinkN 预算 C(fmby²+log²x Nc)+b 压至 (|C|+1)y(B0+Nc)，保留源外部自然数因子；同一族尾部取 VVle、LinkN、SmallLevelRankEq、对数吸收及 F.x1+1 的最大值。HypV 单独不足。
- prop:topg-div-bridge-uniform-548：采用真实 TopShape/DivisionKernelData 路径。ColumnRecordCompatible 的域、秩、选择、角色、元组、常数、指标、全局环境等 HEq 必须是同一记录；pkg_of_rowsK_alt 依 ColTie3.transport、divTied3_congr、divTieDat3_heq 搬运相容后，hOpen 供应 DivInputs0R/ChainTie/FirstCols，ofTied 组装包。保留 C≥0、C≥50C0+10、C≥60ce、Cabs≥1、La≥0 及 hN/hk/tH/hh/hF。核包忘却至列包再至 face 包，不可逆向任意恢复。RecBridge 取 C=max(C1,C3,C2,0)，M 为十项尾部、行记录阈值与 F.x1+1 的最大值；wordFacts/Compl3/degree weight 单调传递给同一 (x,i) 的 linkDIV_at_words，Closed 见证及运输门槛原样保留。真实 hBR 的 bRest、CutUp、rRows、SingleMap、Csz、admissible twist、ComplementTwo、selection Wu 八组输入以及 wire_sel_alt/hOpen/列包存在性仍待核验。
- GeoOne：Steps（crysStep/JumpStep/phiStep）、KSAll（stdEx/kSEx/kSNice/ksGood/ksCong/ksHodge）、PlanEx 组装；ksHodge 依 HolomorphicLefschetzFormula 和 FixK；WeightOneGeometricRealization 调用有限 étale Lefschetz 对应，须核对具体模型、系数、固定点及 Hodge 识别，不以一般迹公式直接替代。Development 从 GeoOne 取 SeedFinOdd，独立 wtLacEx 给 CongFinOdd；TLiftK、congPhi、descOffT、limFinOdd 组装 CoreAll，再经 spherical/unlinked/Iwahori 真实相容得 Row0，最后 Row0.row0b。TLiftK 依 TPGHolds 与半指标格。RecTExists 由 artEx/cuspEx、Pr.exh/multi、exists_isLExt 及 extDim/Tw/Dual/Inj/Depth、typeIff 给 IsRecT 全部字段；LLC 可引用但不能略掉规范化及 depth-zero 附加条件。
- Theta 最终入口：nonempty_hyps_definite_side_of_closed_bound 要求 P,F、ThetaIntegralsAgree、LocalMatching、CovolumeBoundOfX、RecTExists、所有依赖参数的 linked norm 条件。functionalsSeparate/test vector assembly/fit 供给 RowRat 与 Fourier 系数，evaluation grid 和 rowFun 分别给 CF1、CF0，后续统一 CF=max(CF0,CF1) 及 GridA，open/extension/linked bundles 与同一 hN 供给 HypsAlt。TopPlug 取 lambda=3/2，VWinAt(psi,401) 经 SupplyChi 给 HostExW，GChi 的 EAtH 和 VVle 给 EFamC 与 HypV；TopG 与真实 Chebyshev 窗口/ FormB 得本原非消失，再由有限 Euler 因子及函数方程反射。无条件几何/Theta 供给未验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 src/Development/AutomorphicArithmetic：CharacterBoxes/MainConclusion.lean ee340012ab19713a8acfecf8adc6a331cbc2f1a4、ZeroFreeAllOfTopG.lean 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1、RiemannHypothesisOfEveryCharacter.lean c6dfef5bfa62aa0ef1cd1481833e1cd2475cbbbc、ShapeWin.lean 884e55f808de32034259a8bb2d74043e2e933430、DesWin.lean 94820ef32775f43f41c61da2b892a121d0549b86、DivinNOfHypV.lean 5321920359316653b7627951429a6d7555c311b0、Supply.lean b104f034fc9c13758e280d1b7d33ac1ea370663a、SupplyChi.lean 339885b77069601fb716a60739369805241e8222、Imprimitive.lean 97cbdce9fcc91c4f0dcc25fef62daf4c95724afa；ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean a13ba1f8c38d4dbf2ddd809fbf9610a007936c24、DIVRecBridgeSel.lean 71b97c08ecfdcb6ceb1a90ddefbb43c98d40d1f3、TopShape.lean 3f791ca182db235c4a8ff582d3f038019320d5cd、SiegelEisensteinSecondTermHypotheses.lean 42abe20ee235820aaa924dbabce5e1d2c2540380、TopPlug.lean c51cb6b5bd4bf2944ace89e00a2990da16bd519a；AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean 4cba179acd45ac08d3cad21f51c9b9d62715a9a4；Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean f769999ac5e49241993e5efbf81e4d2cded18acd、GaloisRepresentationsOfThetaLift.lean 869a5e68fcff90c1ee29a6dae75594ed8a59ada9、Development.lean 4d4d9506494734f28fce7d39bac1a50650ecf148、GeometricFlagBases/WeightOneGeometricRealization.lean 4af6c909184001b272f7bfc504eac4606dcda763、GeometricFlagBases/GeometricRealizationOfWeightOne.lean a3966183e2d20f54fc7109a14dcf14979d89d8e1、GeometricFlagBases/GeoOneOfParts.lean 3954be7d48aae14c9c362152bdb3fffdb968fa05；Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TLiftK.lean e9101ee7d8551561a1d6ca3b18fdcfe84dbfc713；Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean 268786576f96cb5a2cea5fab2da4cf4f291c1116。相对 src/Formalism：SharpRestriction/ParamsHeightRankConstant.lean 2738cbe547de9678aa56d2c5a59d669a4b848af6、LocalToGlobal/Divisibility/RecBridge.lean 7feeab6e0483aeb44a7b36e75af04f8e8a792d94。
- 静态质检：原8个编号章，316个文件内标签唯一，新增3个命题环境配对，1处新增 ref 已定义，新增段落未发现未转义的文本下划线，净增9884字符。I 条件终端重核；II 统一选择及预算、V 核包至整除桥条件重构；III 真实供给图核对；IV 保留 v0.234 条件重构成果。下一优先级 Lefschetz 对应、TLiftK、theta_integrals_agree/local_matching 与 wire_sel_alt；不再扩张已重构有限最大值、预算、范数旁支。尚未完成整本 XeLaTeX、Lean 内核重放与公理审计、精确文献编号、第211章反例隔离、独立专家复核；不提交未经验证的 PDF/log，不声明 GRH 已证。


### v0.236 — Lefschetz 分块拼接、Theta 非消失与真实列包（2026-11-25）

- 基线 c741a1ccf4b5e77322f14e96f60a7ca69da409a7；正文提交 81fc087ab89f8f28aefef31270946c3002184f5e。仅原地更新第548章与台账，新增文件0、编号章0。
- prop:geoone-lefschetz-glue-548：光滑射影目标 Z 的有限整开闭分解，Y_jk=c1^{-1}(Z_j)∩c2^{-1}(Z_k)，有限 étale 限制、Hodge 直和与迹的开闭自然性，算子迹只取对角块（不声称非对角块为零）；重合点唯一落入 Y_jj，再分源整分支。det(1+TA) 系数为外幂迹，不要求可对角化，切空间矩阵相似保留分子和分母。空源用 Hodge 有限维性。整情形 HolomorphicLefschetzFiniteEtaleIntegral 的函数域双嵌入、有限射影覆盖、约化纤维、正则参数及 Cech 比较调用已核读；真正 chart 级迹公式、覆盖供给和 IsTan 识别仍待验收。经典对应定理的适用条件与纸本编号未独立核验，不以自映射公式无条件替代对应公式。
- GeoOne 的 KSHodge 真实额外入口是 FixK、KSProj、MarkWeightedFixedPointEqDefinitePairOdd、TraceDefinitePairsEqAutomorphicTrace，随后 HodgeTr/HodgeEig/KSBc/SpecConj/MemOp/OccOf；不能由一般 Lefschetz 公式或有限维性单独推出权一几何实现。实际群侧加权计数及自守迹仍需独立核验。
- prop:tlift-absne-548：三重积绝对可积与 Fubini，内积分为 1_H(b)κ s(c)c0(c)，正有限测度 H 给几乎处处可积的截面，从非零 κ 降下 sc0 的可积性；积分=μ_B(H)κ∫sc0。若 K 上 sc0=r>0，补集 |sc0|≤rw，且 ∫_{K^c}w<μ_C(K)，则反三角不等式严格得非零。不能将严格尾界弱化。TPGNonVan 实际由非零自守向量的矩阵系数、开稳定子、S0∪R、Tail、BumpAny、Datum、SchurStep 与 Haar 分解供应前件。TPGRallis 在 s0=(d−n)/2，以 t0<d/2 的高度可积性、控制函数及全纯恒等定理传递 doubling 配对；零提升令配对为0，非零 Haar/截面常数回收积分零，与 absNe 矛盾。不得跨未排除极点，或默认 Rallis 给任意提升非零。TPGTop 的 brEx/hgtFst/realPair、liftAut/projEx/readLift/absIso 和真实 Tools 仍需验收。
- prop:theta-step-scope-548：区分 WeilTensorModels 的实际 LocalMatching（同一真实 R,Rf）和 ThetaIntegralsAgree（Decay、OneConst、Coinv、全局 StepBeta/Alpha），与同名 HeckeThetaIntegrals 声明不混用。Match 需有限纯张量和及逐项 PolMatch 的趋近序列。OneConst 需真实第二侧非零积分、唯一比例且比例非零；Beta 的 uCS=1、cL=uc1 与 Alpha 的 c=CSLc1 在两侧 OneConst 下推出相应 L 值非零。不能用欲证非零反向补比例非零，两个 Step 的自然数截断及全局符号量词保留。theoremK_head2 经 modSt2、EisBL、SiegelWeilStd、closeSph 到 agree_of_leaves；末端 agree_of_parts(KDecay,kConst,KCoinv,kBeta,kAlpha) 与 matching_of_parts(kReal,kFin)。分歧/非分歧及实位匹配、锥分解、PolZero、EndA/EndB 等真实叶未全部验收；下一步审查 PolZero 的已知在1非零性是否严格足够，不能假设目标右半平面非消失。
- wire_sel_alt：同一 SelectionBundle 的 tup_all_used、真实基底秩、dcPt 供给 DivRows3/RowsHoldDcPt3；Wire4F 固定 F,CH，Ce,x3 来自 DIVinN，Cd,x4 来自 DGamSize，C,x1 来自原行，x2 来自 SingleMap。c0=c0F(F.Csz,F.Cc,F.CYL,F.Ct)，ce=ceF(C,Ce,2+9max(Cd,0),c0)，C_pkg=max(0,50c0+10,60ce)，x_pkg=max(x1,x2,x3,x4,x0F(eps,F.Ct,F.Cc,CH,ce))。保留 C_pkg、原 C 与 RecBridge 最终 C 三者区别。真实 covol/onto/lamLow/seeIso、miStar、fun0、primitive/separation 与 arithClause_rec、gamma_size_of_sizeData_alt 供应点包；InpAtOf 经 inEta3_num、what2 的 RowsU、ArithAt、LiftExponentAtTwisted 给 DivInputs0R/ChainTie/FirstCols；PtKOfReal 依 Q.zs/s0/s1/col 和 dcPt_move 识别同一核包后调用 pkg_of_rowsK_alt。数值前件由 C_pkg 满足，Cabs=2、La≥0；进入既有 prop:topg-div-bridge-uniform-548。实际满射、等距、行记录及算术供给尚未验收，不从同维数推得。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 src/Development：AbelianVarietyTheory/Proofs/SatakeParameters/LefschetzFixedPointFiniteEtaleCorrespondence.lean aac9adb87289e23b0695ccf0307535f9a9f91713；AutomorphicArithmetic/Foundations/EtaleClopenDescent/LefschetzFixedPointFiniteEtaleCorrespondence.lean e8dda5d174faa367dd7e786b98a5a68308efc83d、HolomorphicLefschetzFiniteEtaleCorrespondence.lean 5e48d68bd19325dec671134153387ad2e5a2f274、HolomorphicLefschetzFiniteEtaleIntegral.lean 9667312963099c67e466867e2db55d65d9bd853c；AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/HodgeTraceOfLefschetzAndGroupSide.lean 65c990e6ffacb42c8d79f1628f3cedb04e316d2f；同 GaloisRepresentations 下 ThetaParseval/ThetaKernels/TPGHolds.lean c621b46b313d554ed00af05fb0ab8eb4c5050c60、TPGTop.lean c1e81ba09c0e00fba45da9250509c36a72714bc1、TPGNonVan.lean b2582efa4d9f75ff74c839246fb385a6e20a2e28、TPGRallis.lean 08ba03346c17fddf8078b6f8bea4f2999251d265、ThetaParseval/BlockDeterminants/AbsNe.lean c04ecf97717ee43cc5c397098c2f425df93548fa；WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean 61ff0c7c5ee7e5df0681112d6727ab143c3b6996、SphericalLattices/TheoremKSphOf.lean 5849b9909658a16378aa42b3aecfa34a39b167c6、SphericalLattices/SphericalClosure/CloseSph.lean 9a15ec479fb007975f15b6df7fe5fe46615e4f8f、AgreeOfLeaves.lean 7ded8dbfba9d886440ccb88f4333e9af2f6b8b0d；AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean 4d0d94fd3fd9368e5428c05402979d6dd5123b4d；AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean a13ba1f8c38d4dbf2ddd809fbf9610a007936c24、WireSel.lean 2ee44cefb96bcaa4fc3bb8bf3e82f17ff3773f8e、Wire4F.lean 4c6a6c9aad66a5ee0f891a61eeaccd6e2102e469、PtKOfReal.lean 5d066abf4739477ad6edb478b5451e5742a8e228、InpAtOf.lean 409c1c538dbd31ca9cd8ed0aa0b604c16aac0fdc。
- 静态质检：原8个编号章，319个文件内标签唯一，3个新增命题环境配对，2处新增 ref 已定义，新增文本无未转义下划线，正文新增8334字符。I/II/IV 维持既有条件成果，III 的分块迹与 TLiftK 非消失条件推导、V 的 Theta 递推边界及实际包常数推进。优先核验 PolZero/EndA/EndB、chart 迹公式、真实群侧加权迹及全局公理依赖；停止扩张已重构分块迹、Fubini 主尾比较、比例非零、最大值旁支。整本 XeLaTeX、Lean 内核重放、公理审计、纸本文献精确编号、第211章反例隔离及独立专家复核尚未验收，不提交未经验证的 PDF/log，不声明 GRH 已证。


### v0.237 — Hecke 整数特殊值、PolZero 与 Theta 端点依赖审计（2026-11-25）

- 基线 a349ce503b34e914fd3ca9c69e81ff8f8a137670；正文提交 7cc16154e33b3a11f328b841135e3d0e79f1730d。原地更新第548章与台账，新增文件0、编号章0。
- prop:theta-integer-critical-548：CM 酉角色纯角权 m_v，至少一处非零，排除纯虚范数幂；直接引用经典 Hecke–Tate 延拓、函数方程、Euler 乘积及 Re s=1 非消失。整数 j≥1 直接非零，j≤0 时 1−j≥1，逆角色非零，原 Gamma 参数 j+|m_v|/2>0 排除平凡零点。不能推广到临界带的任意复点。实际 Published.HeckeLEntireAndNonzeroAtOne 只要求非范数幂的全纯延拓及非平凡角色在1解析非零，纯虚范数幂分支用 Dedekind zeta 在 1+it (t≠0) 的经典非消失。Bridge.exists_weights/params_of 识别 CM type 角权与虚范数参数0；ConstOfGood.lInt2 由 Geo.kappa 的严格权界 |m_v|>a+a'，对 ν、ν^{-1} 给全部整数 2j≥−(a+a') 的非消失。实际局部角色桥仍须规范化验收。
- BotAsm.pair_ne_zero：1≤n<d、d=2k、s0=(d−n)/2，右侧绝对收敛域 Z(s)d_T(s)=H(s)∏_{i<n} L(s+n/2−i,χ)，hasProd_off 仅删全部上方位分歧的 Euler 因子1。NormZeta/BadFactor 全纯性及离散异常集允许恒等延拓，不除以 L；零 Theta 给 Z(s0)=0，BadFactor 独立给 H(s0)≠0，而平移点 k−i 为整数且 2(k−i)≥−d，LInt2 给每因子非零。nonZeroBottom_of_doubling_integral 对 ν/ν^{-1} 两侧应用；NonZeroAn 另需真实塔、SplitEx/ToSo 等。此路线不等于 v0.236 的 absNe 主尾比较；未独立验收 BadFactor、NormZeta、真实局部积分。
- prop:theta-polzero-herm-548：HermLine 的共同交叉内积系数 c 给 D_t=U_t−cV_t 与 V 正交，差内积 λ_D 倍 V 内积。但单凭 HermLine 不足推出 λ_D=0；必须保留 CoefLine 给的范数传递 ||B(D_t0)||²=λ_D||B(V_t0)||²，ThConst 与 Fubini 给 B(D_t0)=0、B(V_t0)≠0（非零见证与非零体积）。于是 λ_D=0，紧商连续函数零范数给逐点 D_t=0，另一侧非零见证排除 c=0。PolConst→Match 需实际序列及积分连续性。ConstOfGood 用闭左稳定子、normOne_mem、StrongApproxSU，p5 为经典在1非零而非目标非消失。HermLine/CoefLine/ThConst 与真实非零见证仍待独立验收。
- EndA/EndB：diff_data 将积分差置 Sig，拆两常数项分量；EndA 用给定系数等式、MatchStab、comp_zero 与 BetaZero 消两分量，zero_of_line 用 CuspOfLine、OrthIso/OrthAn、PerpZero 回收。EndB 消第二分量后用 Pure 的第一分量，sumB 对 p 严格递减归纳，保持 q≥1；p=0 由 TowerB/AlphaZero，p>0 由 TowerCodimensionTwo、alphaLow、twoStep 降至 p−1，a 减2，q/a' 保持，SigRe 右平移可逆。EndCore 的 OrthAn 经 NonZeroAn/NonZeroBot，不显式输入 StepAlpha/StepBeta 或 GRH；不能据此宣称全局无循环，仍须核验真实叶及系数等式。
- chart：field0_of 将 a>d 归为外幂和行列式系数两端零；a≤d 以固定点处分母非零的 g_l/c 供给 Y1。PFieldLe.fieldLe_of 由 ZEx/ZId 对角类分解、YMain 局部代表、同一双图 Cech 余循环 bt、LCupRel/EdgeB/TrTop 边界消去、ResidueOfTraceIsFiberSum 与局部 ValG 取得留数公式，保留符号 (−1)^p。经典参考定位 SGA 5 Exposé III appendice 的凝聚层 Lefschetz 公式（公开目录 https://grothendiecksga.com/read/sga5/en/III.html），但具体局部项、有限 Tor 维/Tor 独立适用与纸本编号未核验。继续聚焦 YMain/ResidueOfTraceIsFiberSum、顶次迹/对角类及 FixK 群侧计数，不重复分块迹和维数消去。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 src/Development：WeilBound/ThetaLifts/Reductions/TopPolarZero/PolZero.lean 53e3dd1eecd90129f30180a66820109d0c8b54be、SphericalLattices/SphericalClosure/EndCore.lean c32993fc08a31615b2d84fbaf18abc4fdbfc87d0、LatticeBasics/PolZero.lean 1c4df9613cd7ab9604ec9aca188ccaa1685df842、LatticeBasics/BotAsm.lean de3e30d43431c4ea373b47a59dc6aeaa4371d70a、EigenvalueEndgame/TowerCodimensionTwo.lean 330a252048fb236de6d08bdfb3d3832f183cd6da、Reductions/WeightConstants/ConstOfGood.lean 03f3d5ba6beb4e2237acf4263f7e506483c819f9、Reductions/WeightConstants/Bridge.lean 3f2a542ddb11f9980f8030fd2b14391de287138e、LatticeBasics/ExistsIsHeckeLOfCompleted.lean a9870cbfacc6ffa1c17c95759232ef2ffff16239、LatticeBasics/ConstOfGood.lean d82aea156f1521629b3dab338b30ad81321e91b7；AbelianVarietyTheory/Proofs/TwistedOperators/HeckeLEntireAndNonzeroAtOneHolds.lean c01065ba01809142bda080d78a6bf1731d17a1ef；AutomorphicArithmetic/Foundations/EtaleClopenDescent/ExistsChartLiftOfFiniteCover.lean aa898cb3ce99a811c8b03688d252f5a23a259f1b、Foundations/GaloisRepresentations/LocalMaximality/TraceEqZeroOfBot.lean 1e6dca2e107bea366e513c9ab9f24308b87ac1e1、Foundations/GaloisRepresentations/LocalMaximality/PFieldLe.lean 062520d4b2dcb369b1c8bb4fecff151617dca3bb。
- 静态质检：原8个编号章，321个文件内标签唯一，2个新增命题环境配对，1处新增 ref 已定义，新增文本无未转义下划线，正文新增6487字符。I/II/IV 保留条件成果，III 的 chart 入口收束，V 的整数特殊值非消失与端点逻辑进一步重构；显式 Hecke 输入不包含 GRH，但全局公理与循环依赖尚未审计。整本 XeLaTeX、Lean 内核重放、文献精确编号、第211章反例隔离、独立专家复核尚未验收；不提交未经验证 PDF/log，不声明 GRH 已证。


### v0.238 — HermLine/CoefLine、坏位非零、有限纤维迹及等秩反例（2026-11-25）

- 基线 18b71c5ec5113828bc27ce4271f515b4f2ff9034；正文提交 bea1a3d8f901746492d2d1694496ac3d743b7811，复核提交 6dffa8cff22d7bae6ddf9a27b02e475791c8d8aa。原地修改第548章及台账，新增文件0、编号章0。
- prop:theta-compact-orbit-548：可数 Hamel 维的连续函数表示，逐点评价拓扑下有限维子空间闭，Baire 给某个有限维轨道片段含非空开集，有限紧覆盖及平移给每个紧轨道有限维。紧开 K0 与统一紧代表集 Ω 的有限左陪集 g_i K0，交织映射 T:D→V 由有限个评价 u(Td)(g_i) 单射记录，故有限重数。紧群有限维完全可约，全部等型空间有限维；不变双半线性形式在各等型上用有限维 Riesz 及 Schur 得特征向量，相应根基 G 稳定，不可约性给全空间比例。不要求无限维 Riesz 表示或可分 Hilbert 蕴含可数 Hamel 维。
- RankPolData.hermLine_of：真实匹配 P、PairsStable、Factor、PairsIrr 及 NonZeroAn/MatchEx 排除第二侧积分 u=0，得 ker u⊆ker v_{s,t}，形式下降至不可约 P/ker u。HermRank 的真空径向 ODE 经 e^{-ct²/2} 积分因子得评价于0单射，有限符号及有限词生成给可数秩；实际 Cartan 实结构块满射性为前件。有限 adele Schwartz–Bruhat 可数紧开基、纯张量与张量积传递秩；HermCpt 供应 definite 紧开 K0、CptAll 给紧代表集。PairsIrr、Factor、真空方程、CptAll 等真实供给保留。
- CoefLine.coefLine_of：固定 y、Ψ，右平移 y 仍匹配，由 HermLine 的同一 λ 得充分右侧 kpair 系数积分比例；SWFull、BoxSec、HgtInt、kpair_cont 给同一开连通全纯域，An.ident 延至 z*=-a/2。实际谱点 K_f=2/vol(V') pet(BΨf,BΨf)，共同体积正有限、Fubini 可用，取消同一非零因子得 ||BΨf||²=λ||BΨf0||²，接 v0.237 的 PolZero 命题。ThConst 再给常函数表达。真实 SWFull/kpair_cont/ThConst 供给及全纯域仍待验收。
- prop:theta-badfactor-constant-548：对 A 内非零系数支撑 S，若含单位邻域、落入紧集且 m=m(1)≠0、高度1，则 ∫_A m(g)h(g)^{z-s0}=m(1)μ(S)≠0，为全纯常数。BadFactor 的 T 内 Bump β_v、T 外真空及无穷 f0 构成非零纯张量；坏位局部二分由不同酉特征值正交排除非整非零贡献，好位 VacFix2、无穷 RealInv、有限部分积极限与逐点评价连续性给全群固定。单位邻域由系数连续性及 int_nhds，紧包含由 StabEx；真实 Bump、VacFix2、DblX、RealInv 保留，不把单位邻域非零单独视为积分非零。
- 有限纤维迹：DeRhamRestrictionTraceDegreeOne→trF_locCoch_eq_finsum_fib，将顶次系数映为函数域迹及 Laurent 常数项（限制在标准坐标环为原点评价）。TraceEvalOriginEqFibreTrace 实际调用 finite_cover_chart_smooth_normal、integralClosure_projective_over_standardOpenRing、trace_quotient_eq_of_projective；有限投射局部自由，乘法矩阵迹模极大理想交换，经真实商环同构得到纤维迹。有限约化复代数为复数有限直积，迹等于无权评价和，非约化时不能省略长度。上游投射性几何前件待验收。
- PYMain：CRT 选 h 令 e(h)=locTerm(A_e,a) 于 Fx，其他纤维点为0；ValG 给分子系数，det(1-A_e) 非零使乘回分母合法；YBig 给实际余循环，YCmpG/YCmpT 的两差为同一 mixed 复形边界，合并后 TrTop 消边界，有限纤维迹回收局部和。不能以 CRT 数值存在代替余循环存在。WeightedCountDefiniteUnitary 的 marked_field_pairs_sum_eq_definite_pairs_sum、complex_count_regular_marked_points、finitely_many_marked_classes_term_degree_one 及 trace_definite_forms_identity 仍需核验。
- 第211章：实时回读 main.tex 指向 chapters/205_212_null_gram_density_boundary_audit.tex，blob 6a344dc632a8d6b7d2404a15bfcb7bae17d8d828；反例保留 n=M=1, Q(i)，好位因子 1−χ4(q)/q，任意有限初始集继续加入 3 mod4 素数使乘积任意大，违背无条件有限子集网收敛。固定源文本检索定位 SchwartzBruhatConvergence 定义与 SiegelWeilPureFormCase 前件，不是内核证明项依赖审计；当前 BadFactor/NonZeroBot 的 n<d 不自动说明全局反例已隔离。保持原章，待实际 print axioms、proof term 可达常量审计，不宣称全局无公理或循环。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 src/Development：WeilBound/ThetaLifts/LatticeBasics/HermCpt.lean 24ccc3389ccf5d1d062d587f14ec4d3f4775b508、HermRank.lean 60391a05b0120556d21d70f9c2c9083daac0938c、RankPolData.lean fd77f7b4421893f8b37557167dc8820f83483ebd、FinOrbit.lean c370f795700da53ea446b08f21baea0a9a1e5d2e、CoefLine.lean aef065b49dd25f8c44f8a84762661e4c2e1682b5、BadFactor.lean 363869e28e502eadfd5a304984f83157ccdce823；AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality/ResidueOfTraceIsFiberSum.lean 783c04edc9e9503f52e4929c39f79baf67f0d384、DeRhamRestrictionTraceDegreeOne.lean c3949c99e21966aac0e1380f2617c3b4102ed721、PYMain.lean 4b34bd8ee5fb4d8427809b083543a44c5e3a9657；AbelianVarietyTheory/Proofs/SatakeParameters/TraceCechCochainFractionEqSumFibreStatement.lean eaeb0001fbce9471628f586a9c86b5191e3add72、TraceCechCochainFractionEqSumFibre.lean 11ca8e051e3ea52604fbc4cb95379e57cf8e63c1、TraceEvalOriginEqFibreTraceStatement.lean 573f09543d2d596c5ef2003c30b5a484634c9fc0、TraceEvalOriginEqFibreTrace.lean b1f3c65f4cbf7d12480b95d4fbd1b239279af150；AutomorphicArithmetic/Foundations/GaloisRepresentations/DefiniteTraceForms/WeightedCountDefiniteUnitary.lean 3e0be200c195e7347f038f7ed2d3e207baa31f64。
- 静态质检：原8个编号章，323个文件内标签唯一，2个新增命题环境配对，4处新增 ref 已定义，正文净增7977字符（含复核）。I/II/IV 保留既有条件成果；III 有限纤维迹条件机制、V HermLine/CoefLine/BadFactor 条件推进。下一优先级实际 PairsIrr/Factor、Bump、YBig/YCmp、群侧固定点/迹计数、真实 proof-term 依赖。停止重复已重构的紧轨道、比例与有限纤维线性代数。整本 XeLaTeX、Lean 内核、公理与循环审计、精确文献编号、独立专家复核未验收，不提交未经验证 PDF/log，不声明 GRH 已证。


### v0.239 — 匹配不可约性、张量核、局部格分离与群侧迹（2026-11-25）

- 基线 a87f03f441b9a539a3442503ce11ff283229207b；正文提交 97a533531e0ca15ec8c3eed0376fdc01dd8ca600，blob 88539d06271ff98a55841e3c2384eda67a03bc5c。原位更新第548章及台账，新增文件0、编号章0。
- prop:theta-finite-tensor-density-548：非零可数 Hamel 维复简单模的交换除环为复标量（Dixmier 引理，非标量 D 的 (D−λ)^{-1}x 给不可数线性无关族）；直接引用 Jacobson 稠密性，有限张量展开的各局部基向量可逐因子任意指定像，分离某非零系数 a0 并使 a0⊗任意有限侧张量落入稳定子空间；空位集亦成立。PairsB.fill 取 Cl_T 与第一侧稳定子空间的交之第二投影，LocRepEx/PureAct/fin_ops 给局部单因子作用；无穷侧紧群稳定及 PolFin 的有限维轨道闭性使逐点导数保留，非零真空取值乘积用于提取无穷导数，IsRealMaps.irred 给联合不可约性。definite p=q=0 令 Cartan θ=1。pairsIrr_of 取共同 T0∪T1、同一标签，fill 得 z∈N，差 y−z 属于已包含的零匹配核，故 N 为全空间。实际 IsRealMaps/IsFinMaps、LocRepEx、ArchOp、PolFin 仍待独立验收，不由 HermLine 反向供给。
- prop:theta-factor-tensor-kernel-548：多线性映射在任一局部投影核消失时经各像的张量积因子化；域上张量积保持单射，故有限张量和的零关系给积分和零而非每项零。Factor 第一侧用真实 KDecay/Kills、exists_Ilin 与共同真空 exists_pureML；第二侧必须在 So 上先以 so_proj 将特殊位 v1 因子投影到 SoLoc 的线性张成，全局投影固定 So；新旧张量和相等但原各项未必在 So。v1∈T 用 tens_eq_map，v1∉T 仅改变共同外位真空，不假定投影后真空非零。保留 Kills 的真实消去及 KDecay 收敛。
- prop:theta-bump-lattice-dich-548：L=aM_nd(O)，Y0 有整右逆 R。若 gY0−Y0=aA+gaB，右乘 R 得 g(1−aBR)=1+aAR；两侧整矩阵模极大理想为1，故 g,g^{-1} 均模 a 为1。否则满格 L+gL 的格基及导子 O 的加法角色给线性泛函 ℓ 在 L+gL 上角色平凡、在 gY0−Y0 上非平凡。NearUnits.bump 的 Y0=[I_n 0]、Schrödinger 紧开格陪集指示函数及共同深度 a；near_UA/near_units/exists_level 给实际整性、行列式角色与模因子1。源坐标 g0^t/invT 需保留。第二分支 Heisenberg 迹配对的不同特征值给酉正交，接 BadFactor；保留 dictX、section_statement、split place、导子及 Weil 酉性。PresDOf.vacFix2 另用 s0 n0 s0 p 分解，s0²=1 的特征值两次相乘、n0 特征值1、p 的非负实特征值模1，共同排除负号；真实分解与 rule_diag 前件未独立核验。
- 有限覆盖投射：IsFinCover 的标准仿射 A 多项式环、有限整闭包 B 光滑正规；A 正则、B 正则故 Cohen–Macaulay，going-down/incomparability 给局部维数相等、有限纤维维数0。直接引用 miracle flatness，有限表示平坦模投射；补足 v0.238 的迹基变换入口，不把一般正规有限覆盖视为 CM。仍需实际 IsFinCover 光滑性。
- YbValTensor.yBig_of：m=(-1)^d h dt1∧…∧dtd，扩大 Koszul 生成元在固定点取值0，其他纤维点 h=0，LocMax/YKE 给 r_l m 落入参数子模。KoszulCocycleExistsWithPrescribedComponent 给指定分量，RS 单位重标度，唯一非零 (0,0) 列；YCols/YKE 给交上差为边界，CechKoszulSystemCocycleGluing 给总复形余循环，乘回 x0^d。真实指定分量引理、gluing、YKE 尚待独立验收。
- 群侧：MarkWeightedFixedPointDefinitePairOddOfCounts 对各首一 n 次 P 选根枚举，P.reg 给无重、唯一正签名实位固定嵌入，Pair.mark_unique 给不可约有标记类唯一指标；可约有标记类的消去 h0 保留。FinitelyManyMarkedClassesTermDegreeOne 供给支撑，才可交换有限根和与类的 finsum；MoveDefInv/cls_equiv_dcls_irr 保持权并搬运有限支撑，rootSum 回收。LieModelBaseChangeMap.trace_definite_forms_identity 经 bi_invariant_test_function_sum 与 heckeTrace_definiteForm_eq_sum_conjClasses，符合筛选类用 hξ 识别表示迹，不符合者用 hvan 轨道积分零及 centSum_eq_zero 消去中心和。真实几何、轨道公式、支撑与消去前件待验收。
- 第211章：局部 Bump 的 n≤d 不等于全局乘积收敛，不扩大 NonZeroBot 的 n<d；没有内核证明项可达图，不宣布等秩反例隔离或全局无公理。原章不变。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。相对 src/Development：WeilBound/ThetaLifts/LatticeBasics/PairsB.lean 9256657341bdd99622b831288fb1a62ca72162ff、PairsIrrOfArch.lean 2778968c4f31589455b96431781439f4d4dbf283、PairsD.lean 37339421c3c440f587cfac18e98d4f96a10f6cd6、BadFin.lean cf8da72297d3ee86b94d78876d42a1af93b630d1、NearUnits.lean 2139ea7e214337b10deb2edf88c3ebe06cffcf34、MemLam.lean 0195109846f5795a58a10a7d5b273c605205a51d、PresDOf.lean 9a3f4abb8a99983d50530b1906ff96d775200566；WeilBound/ThetaLifts/CartanFactorisation/Factor.lean 98f53f7c690f019bb9855325e43d3cb1433bc992；AbelianVarietyTheory/Proofs/DivisorProofs/LieModelBaseChangeMap.lean 1bf5f265e0963fd84ef463700492a03db83264e1、IntegralClosureProjectiveOverStandardOpenRing.lean 1c63cb6c59fcc27aaa1d90cedd699d904853efe5、MarkWeightedFixedPointDefinitePairOddOfCounts.lean 8ef689a66d2896954d106b269a6cd552664b5d1d；AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality/YbValTensor.lean 713ef206b7aab64a83334ba5889bd1fce948ebbb。
- 静态质检：原8个编号章，326个文件内标签唯一，3个新增命题环境配对，2处新增 ref 已定义，新增文本无未转义下划线，正文新增8003字符。I/II/IV 保留条件成果，III 群侧迹与有限覆盖、V 匹配不可约性、Factor、Bump 条件重构推进。下一优先级实际局部不可约性和 Kills、Koszul 比较、群侧轨道公式及全局 proof-term 可达性；停止重复已重构代数/格计算。整本 XeLaTeX、Lean 内核及公理审计、精确纸本文献编号、独立专家复核仍未验收，不提交未经验证 PDF/log，不声明 GRH 已证。


### v0.240 — 局部匹配、积分消去与 Koszul 指定分量提升（2026-11-25）

- 基线 21c7de67f775d7456d6eb7b616372582991d32a5；正文提交 1a8ebe94d9cd12822069b49dfb3fa52d53f21e71，blob 72b7fed9ad758a72ac2924c8dd6b125d26a1f5bc。仅原位更新第548章及台账，新增文件0、编号章0。
- FinSplit.kFin_of 按 v∈X.T、非分歧分裂、非分歧非分裂三类组装同一 IsFinAt 的九项字段。FinRamOfNarrow/FinSplitOfNarrow 的 HidaSetting 需严格 a<a'、奇偶、光滑酉角色和导子条件；NarrowBern 使用标准化 GL 行列式角色诱导的不可约性，仍需匹配源 indSp 及 GeometricLemmaFiltration。分歧 RamMaps/Nonzero 给稳定非零像→满射，split dictionary/ActsUniq 搬运两侧共同模型；非分歧整群上归一值1通过 Iwasawa 及诱导变换律给全函数相等，不只比较单位值；分歧 zeta 等标签另用真实字典。
- prop:theta-inert-cyclic-548：K 不变泛函 l 杀稳定增广核 A，l(s)=1；系数 c(x)(h)=l(hx) 的像由 c(s) 平移张成，有限 K 平均模 A 为 bs。非零 c(x) 选 h 使 l(hx)≠0，施 l 得 b=m l(hx)≠0，故任意非零稳定子空间包含 c(s)，全空间不可约。对应 FinInert.reach_vac/map_coef/finAt_sph。两侧共用实际球形系数 Ω，保持群内外等式、coef_aug、coef_transl 及满射。VacInert/SphFun 的真实供给仍待验收。
- KRealAsm.kReal_of_lie：onePlace 给各无穷位同一 N_w 与 IsLift，两侧第一 Lie 扭乘 ±κ_w/2 与角色差抵消；第二共同作用 sum_w(N_w(Y_w)+mβ(w)tr(Y_w)/2)，mα/2=κ/2+mβ/2。FockEx 单射、PolRange、左逆及共同框架给映射；i_kline 与局部有限指数传递紧群作用，不从 Lie 相等自动断言全群相等；i_tensirr 逐位选生成元并减去标量，需真实 onePlaceD/IrrGK/ScalarEnd/i_kline。
- prop:theta-kill-spherical-548：半正定不变 Hermitian 形式 β 的增广核 A，稳定真子空间 N 包 A，s∉N 且 V=A+span(Hs)；加权有限平均 sum w_i k_i y−cs∈A，w_i k_i s=s，先得 c=0，再由 β(s,sum w_i k_i y)=(sum|w_i|²)β(s,y)=0 推出 β(s,y)=0，平移及张成给 N⊂rad β。killFin3 以局部更新 j 与 u(x)=I(jx) 形成 Petersson 形式，Cls 保证线性、连续、平方可积；I_left 杀增广差，右不变测度给等距，零范数+连续性+全支撑给处处零。KillInf.killInf' 的 L2.skew 使 rad β 对 Lie 及紧群稳定，含增广核；RadMax 对 N+rad 的二分、JoinTri 排除两真稳定子模和为全空间，从而 N⊂rad。特殊位 v1 需 SoCoinv 的 augOn 与 KCoinv 的 So 稳定；Kills0Of 在 q=0 用特殊位同标签替换到 SoLoc，差属 augAt，积分保持。实际 Cls、RadMax/JoinTri、SphTri、SoCoinv 等前件保留。
- prop:geoone-koszul-lift-548：双复形 δ²=∂²=δ∂+∂δ=0，指定 p=d 顶分量 δc_d=0、δy=∂c_d，低 p 列 δ 精确；c_d−y 的误差为 −∂y，反交换律给 δ 闭，递减 p 选 y' 满足 δy'=−∂y，有限次消去且保持指定顶分量，d=0 亦适用。KoszulTwoExactOfGl2 取 Q=img(e)，p=|I∩Q|；r_l m=sum_j r_e(j)g_lj，初始修正分量用两次 cubeSign 的乘积，δ 作用时缺失 e(j) 的符号平方1，给 δy=∂c_d。SubQEx 的低 p 精确性不可省。CoordinateSystemDegreeTwoOfUniversalDerivation 合双 Čech 指标，初始 (1,1) 外次数2，次数3 的 (0,3)/(3,0) 为0、(1,2) 为 c_ij−c_ij'、(2,1) 为−(c_ij−c_i'j)；差为列边界，用实际 L2 提升准则保留指定列。真实 SubQEx、L2、KE 的具体几何供给尚待验收。
- 第211章：固定源文本检索 SchwartzBruhatConvergence 命中定义与 SiegelWeilPureFormCase 条件声明，检索后者只命中声明；TheoremKOfMod 实际给 closeSph 的 EisBL/SiegelWeilStd，不直接传入该反例命题。这不是对全部传递依赖的否定证明，仍需追踪 Poisson、常数项、全纯首项及归一化的实际内核证明项。反例原章不变。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。核读相对 src/Development：WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/KRealAsm.lean 608f8c00c1f5ce25254dd169579a67ae60d0e971；WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/FinSplit.lean ca2af53a03d011d025f44e24bbf3910e7d003d3b；WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean 61ff0c7c5ee7e5df0681112d6727ab143c3b6996、SphericalLattices/SphericalClosure/CloseSph.lean 9a15ec479fb007975f15b6df7fe5fe46615e4f8f、SphericalLattices/FinInert.lean 02167aae432b74555bd2ff0b0f7db1acaeff0523、SphericalLattices/ThetaKillsCuspFormsSpherical.lean 6b1bc9bd2e91c5402fb87012a633c527e2a4ff79、CartanFactorisation/Kills0Of.lean ffd8c69c3b829de4df48df84196d63dbdb768c9b、CartanFactorisation/KillInf.lean 8cea14995b7c2f9ada9d7c853e08469f10b3f7ec；AutomorphicSpectrum/Proofs/BlockDecomposition/FinSplitOfNarrow.lean d132442b1bb8fb112f6588500a96c995a48b7786、IsSmoothCharOfCondLE.lean 5cc743363a82f331551cf2ba6c3c11377b49b843；AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality/KoszulTwoExactOfGl2.lean 73f327b7fdfac4fa42b3b79d70626c8c92f32404、FiltrationCocycleLiftCriterionOfWdBasic.lean d4a6787f8c345456a8aeca085e8f8e293f8b96b3、CoordinateSystemDegreeTwoOfUniversalDerivation.lean 89129ccc560a98fe7fd559f81107695f49ffacd2。
- 静态质检：原8个编号章，329个文件内标签唯一，3个新增命题环境配对，1处新增 ref 已定义，新增文本无未转义下划线，正文新增6816字符。上一提交的 workflow 查询未返回运行（接口限于 PR 触发的首屏），不能推断全部 CI 状态。I/II/IV 保留条件成果，III 指定分量提升、V 局部匹配及积分消去条件推进。下一优先级实际 onePlaceD、RadMax/JoinTri、VacInert/SphFun、SubQEx/L2 与群侧轨道公式；停止重复已重构的循环表示、加权平均和双复形归纳。整本 XeLaTeX、Lean 内核、公理/反例依赖审计、文献精确编号及专家复核仍未验收，不提交未经验证 PDF/log，不声明 GRH 已证。


### v0.241 — 弱正则 Koszul 精确性、子立方符号与共同不可约商（2026-11-25）

- 基线 8be526a1e335d6fba49bba46fc6809181fdea425；正文提交 e8a5697c1fb20099ee908883cebaeca36988e62e，blob b55d60b07c21b7a995ab95edd712091b9b0e62f5。仅原位修改第548章和本台账，新增文件0、编号章0。
- prop:geoone-koszul-grade-548：弱正则序列 g1,…,gd 属于 r 生成理想；外乘/收缩同伦使乘 g1 在 Koszul 上同调为零。g1 在模块上单射，逐次有限直和给短正合复形，长正合列及长度归纳令 j<d 时该零映射单射，故 H^j=0。不假定模块自由或平坦。对应 KoszulExactWeaklyRegular 的链级证明 Dy=g1 c，模 g1M 归纳 ȳ=D t̄，提升后 y−Dt=g1 z，用单射消去得 Dz=c。真实弱正则及理想成员条件尚需几何供给。
- prop:geoone-subcube-sign-548：固定补集 b，符号 ε_b(L)=(-1)^{Σ_{j∈L}|{u∈b:u<e(j)}|}，逐项比较得 T_b D_Q=D_e T_b；符号平方1，逐列从低次 KE 取原像，仅 |b|=n−m 的列非零，逆变换给总次数 n−1 与 Q 次数 m−1。PSubQEx.subQEx_of 的 RS、WdBasic 是匿名未用参数，不能列作实质数学依赖。真实 KE 供应后 SubQEx 的重排机制闭合，L2 的实际列复形及 KE 仍开放。
- prop:theta-common-quot-548：G 的真子模 R 包含全部真子模，G 满射至两非零模 X,X'，两核真且含于 R，故 G/R 非零简单且由 X,X' 共同满射。CoreLM.coreLM 经 nm_facts、pair_pos/neg、combV/combV'、side_of、la_eq 后调用 common_quot；实际两侧在直积中从生成元对生成 G，投影满射；local_of 给包含每个真稳定子模的真子模，不能以任意极大子模替换。onePlaceD 再复合 thMkC 满射，保留 ±κ/2 第一群迹角色及 0、κ/2 第二群扭项。ScalarEnd 用可数秩与 Dixmier 引理，不重复证明。local_of 的 Casimir 排除、exists_gen 及 pair_pos/neg 仍待核验。
- UnitDef.RadMaxAt 要求根基上的 Lie 稳定二分，保留第一群导数消去与第二群斜伴随。RadOfZero 的代数内积商、局部有限轨道与有限维交织空间并非一般 Hilbert 正交投影，也未被本轮认作 RadMax 的真实供给。HoweInert.VacInert、SphFun 的真空生成、有限平均、两侧泛函归一及全群系数相等仍待实际构造，不能由循环表示命题反推。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；相对 src/Development 核读 AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality/PSubQEx.lean 759eb6ed88cd6d5cbeab42ece727a74702d6a044、KoszulExactWeaklyRegular.lean 829cc1d39190f882da3ca13fc1d9446078c605f6、LiftFactorization.lean 2f478849476638fdb6f4fc46b1aea501322fba9b；WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/KRealAsmOne.lean ae84c8f3a277022ac1d65815f320d2986bb1f3ad、CoreLM.lean 41300d9971463faa6e9ba6ef1f0cf22c3d1264ad、CoreSide.lean d2b579843f0d613b6155063d1f07565f86bd5baa、CoreMain.lean 8aaa644bca449dbe05b0f2f3c3e895cfb52290e0、CoreComb.lean 766610a7fcd343cae399722f73e5d587cff27719；WeilBound/ThetaLifts/CartanFactorisation/UnitDef.lean acd92cc9fcf6a65847e542c049d85b963127166e、RadOfZero.lean f112a1bfa2a3bd704157b32c433caeb5b694d86b；WeilBound/ThetaLifts/SphericalLattices/HoweInert.lean fa2a7e6a9cf0c13953cd00814f16d9abbb9b6b3a。
- 静态质检：原8个编号章、332个文件内标签唯一、3个新增命题及证明环境数量配对、2处新增引用均在本文件定义，新增正文4478字符。I/II/IV 条件成果保留，III/V 两条条件链推进。第211章反例不动，尚无本轮内核可达性证据；整本 XeLaTeX、Lean 内核、公理审计、精确文献编号、独立复核未验收。下一优先级为 local_of 真实 Casimir 排除、RadMax/JoinTri、VacInert/SphFun、L2/KE 的实际来源和群侧轨道公式。不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.242 — Casimir 谱排除、共同商与列拼接符号（2026-11-25）

- 基线 4fb6bc20bd5b018679f7ab0ba889cc41a31c0e33；正文提交 c97638bf1289abf0a225b3f0865fe88dd4a246f0，blob 6f3ef52bee41cdecdb1ed20091f04946647c1777。仅原位更新第548章和本台账；新增文件0、编号章0。
- prop:theta-cas-exclude-548：在有限维局部 C 稳定性、(C−λI)x∈L⇒x∈L、真稳定子模 N∩L=0 的前件下，以 C 在有限维空间与 N 的交上的最小多项式分离 (T−λ)^k q(T)，q(λ)≠0；q(C)x∈N 且属于广义 λ 特征空间，逐次下降给 q(C)x∈L，故为0。R={x:存在不在 λ 消失的多项式杀 x} 是不含循环生成元的线性容纳空间；R 本身未必对所有生成元稳定，必须取全部真稳定子模的和 Rm 后才取简单商。已修订 v0.241 正文的表述，不能把 R 直接作表示论商核。
- CoreMain.local_of：最高权向量的块内降低词张成 B；矩阵单位交换关系、AdjK、最高权条件及有限维正交分解给 B 简单，实际非零交织给 L 简单，真稳定子模与 L 交零。Casimir 标量 c0=ΣΛ_a²+Σ同块正根(Λ_a−Λ_b)，由块内中心性传给整个 B。cas_bound_gl 的两个结论正是上述有限维局部稳定与谱下降前件。CoreCasGl 的块内/跨块交换及 adC_cas 给常数 r+s；StarK 仅排除一级跨块张成空间中实特征值 t≤c0+r+s 的非零向量，含等号。CoreCas.cas_bound 以有限维词长层 F_n、D=C−c0I；核心满射 F_{n+1}=F_n+D(F_{n+1}) 经线性泛函、有限维 Riesz、交换相邻字母降低词长、cas_tensor/cas_one 得出，有限维商的满射不能先验假定。仍须审计 cas_one、cas_tensor 和两侧实际 StarK；不以谱排除归约冒称真实谱界闭合。
- prop:geoone-l2-column-548：水平、竖直微分交换时，总微分 d_h+(-1)^p d_v。指定 p0=n−d 列的 d 次余循环；下一列的水平差必须是 d 次竖直边界，初修正取 (-1)^p0 倍原像。其余误差竖直闭，由低于 d 的列精确性逐列消去，保留指定列及所有高于 d 的零分量。与 LiftFactorization.L2/WdUni 对照，真实 Cech–Koszul 列仍需 SysOk/WOk、ColQEx、KE、局部化及单位重标度，不因抽象拼接而宣告几何闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；本轮核读相对 src/Development：WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration/CoreMain.lean 8aaa644bca449dbe05b0f2f3c3e895cfb52290e0、CoreCasGl.lean b57849b33c029c86ba1aa9a5a996b2350e382eec、CoreCas.lean f824df36a7772544a0ed45ccaeeaa5f44d09a536；AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality/LiftFactorization.lean 2f478849476638fdb6f4fc46b1aea501322fba9b。另核读 HoweInert 的 VacInert/SphFun 条件声明，未认作真实供给。
- 静态质检：原8个编号章、334个文件内标签唯一；新增2个命题与2个证明环境、1个 enumerate 环境数量配对；正文净增4220字符。I 仍为终端归约；II TopG/统一窗口、IV VWin 实际供给未闭合；III/V 本轮推进条件拼接及谱排除。下一优先级为实际 StarK、cas_one/cas_tensor、列 KE 的几何供给及 RadMax/JoinTri、VacInert/SphFun；不再重复共同商因子化、初等多项式分解及双复形递降。第211章等秩反例保留，未取得本轮 Lean 内核可达性证据。整本 XeLaTeX、Lean 内核、公理审计、精确文献编号和独立专家复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.243 — 词长 Casimir 正定性与实际一级谱界（2026-11-25）

- 基线 b338f4498a1044790bcefefc1cc91d6244674b39；正文提交 6eb8c9b307bb669de6d7a4e17798cac7145a490c，blob 68490113ff9acdd88c51974296eb3738ff5f620f。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-cas-word-positive-548：设一级映射 m1:C^I⊗V→M，R_k=c_k⊗1+1⊗ρ_k，交织且 R_{σk}=R_k*。在 N1=(ker m1)^⊥ 上，自伴算子 S1=ΣR_k R_{σk}−(c0+d)I 无非正特征值（一级谱假设与 m1|N1 单射），直接引用有限维谱定理得正定；展开 S1=2B，B=Σc_k⊗ρ_{σk}。长度 n 的词映射 mn 到 F_n/F_{n−1}；Nn=(ker mn)^⊥。将任一位置移至词末，跨块交换误差经块内算子移动降到 n−2，故固定其余指标的每一一级切片在 N1。总算子 Sn=ΣA_kA_{σk}+2Σ_s B^{(s,V)}，A_k=Σ_s c_k^{(s)}；首项半正定，各切片项非负且非零向量至少一个切片严格正，故 Sn 在 Nn 可逆。经 mn|Nn 传给分次商上的 C−c0I；逐层单射下降接 v0.242 的共同商。对应 CoreCasA.cas_one、CoreCasB 词交换、CoreCasC.cas_tensor、CoreCas.cas_bound。使用正交补改写源 Riesz 泛函证明，不宣称逐行复刻；不需要 M 上内积或 C 在 M 上自伴。此抽象机制无需再重构。
- prop:theta-cas-quotient-548：Y 有限维、D 保持 Y 且在 Y 上单射，D'π=πD，则 Z=Y∩kerπ 上 D 单射即满射，若 D'πy=0 取 z∈Z 使 Dz=Dy 即 y=z。对应 CoreStar.star_inj_quot，不可省去 Y 有限维或不经交织直接传单射。
- CoreSide.side_of 真实末项 CoreStar.star_th；CoreGen.exists_gen 由 JointShape 唯一权形、fock_joint_multiplicity 一维线与正交补的最高权存在得生成，再 th_gen_harm。CoreSplit.charSplit 以有限维齐次 W 的角色差像和 K0 及正交补得到角色代表；th_small 依 highestWeightDegree_le，th_next 依第一侧调和分解、升高与负降低在商中相等、charSplit。一级跨块作用降低部分在 d0<2 时零，否则在 d0−2 的商中消失；升高图像在 d0+2 次并提升至 Y=harm1∩polChi∩homog(d0+2)。CoreRoot.root_of_hw 选最大非零降低权差，再降低为零、最高权及 JointShape 唯一性给 ν=Λ−e_a+e_b；若无非零降低则联合调和最低次数 d0 与 d0+2 矛盾。仍保留实际 Fock 调和稳定性、Cauchy 权形、最高权存在、最低次数等前件。
- prop:theta-cas-extreme-548：块内 h_i=ℓ−1−2i，Q(μ)=Σ(μ_i²+h_iμ_i)；跨块根差且 a 为块末、b 为块首时 Q(ν+τ)−Q(Λ+τ)=r+s+2(Λ_b−Λ_a)，共同扭项抵消。CoreComb.comb_pos/neg 用权次数差2强制两个绝对值增量各1，supp2 排除正权形的错误零段加法及负权形的错误零段减法，降序及常值段迫使首末位置；四个严格参数不等式使 Λ_b−Λ_a>0，故严格超过 r+s。结合 star_th 在有限维核中选最高权并用 star_inj_quot，得到一级谱排除的条件证明。实际 supp2、RealData.Hyp 对 combV/combV' 的参数供给及 Fock 最低次数定理未全部独立验收，不宣称 StarK 无条件闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。本轮核读相对 src/Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration：CoreCasA.lean b4ab5fdf7dbe0a4972b77c3ef53843cc39431258；CoreCasB.lean 74e7107b269b4eccacbf49533428de94dea642fe；CoreCasC.lean d8ff9b55df0094610f84b70bd55acefbad21b259；CoreStar.lean 4a807107e3a738f793e868bf0454992de48050e5；CoreSide.lean d2b579843f0d613b6155063d1f07565f86bd5baa；CoreRoot.lean 61d8e301d906634421e41f96971f5134b40e5074；CoreSupp.lean ab1bc95d2b4b623b8c2f213bbadd4f8d1f86d50f；CoreComb.lean 766610a7fcd343cae399722f73e5d587cff27719；CoreSplit.lean 7c82882084690e761cbfe6db646ff4a7fa57b203；CoreGen.lean 397a0fa19def847abf21a15dec4da049a0af3d65；CoreShape.lean ba9f5bb0ae0ced164a5aa80bfa83e2077961cc78；CoreCasW.lean c71ed8f5aae9d38f7ee466345c7719cddf97e348（部分文件为声明、关键证明段核读，非全文件形式化验收）。
- 静态质检：原8个编号章、337个文件内标签唯一、3个新增命题及3个证明环境配对、4处新增引用均有定义；正文新增6453字符。I 保留终端纸面归约；II TopG/统一窗口、IV VWin 实际供给未闭合；III 列 KE、固定点与轨道计数仍未验收；V 完成谱排除抽象链并收束实际 StarK 的条件来源。下一优先级转真实 supp2/Fock 最低次数、RealData 参数及 RadMax/JoinTri、VacInert/SphFun 和 III 的几何列 KE；不再扩张有限维谱定理、正交补、词长分次商等已重构旁支。第211章反例保留；全文 XeLaTeX、Lean 内核、反例证明项隔离、公理审计、准确文献定位与独立专家复核仍未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.244 — Fock 权支撑、最低次数与 YKE 局部精确性（2026-11-25）

- 基线 ceac678da2b8dc499a3d64fa78b7f36068ef7a6d；正文提交 f040025caa8bacbbf55069fbfea6a5ce6b5e0a73，blob fbb1baa9091431d8aefbd27a14ff80ad3e42b471。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-pol-weight-support-548：以负号变量总次数分级，取非零最低分量 P_b；带符号极化方程右侧升一级，左侧保持分级，得到独立变量方阵乘正号偏导向量为0。伴随矩阵、非零行列式及整域性给全部该级正号偏导为0，特征0保证有不含正号变量的非零系数项。交换正负得反向条件。对应 CoreSupp.supp_gen_pos/neg、supp_col_pos/neg、supp2；实际两块分别得到 k≥p⇒移位权≤0、k+q<r⇒移位权≥0，ℓ≥q⇒移位权≤0、ℓ+p<s⇒移位权≥0。须保留实际极化与对角公式，零维块也覆盖，不将一般最高权直接认作满足此支撑。
- prop:theta-fock-min-degree-548：将第二群调和方程的混合二阶导数记作 g_acd，S_ab=Σ_cd⟨g_acd,g_bcd⟩，总和0。异块行为零，同块升高方向经 Fock 伴随性与最高权条件识别为平方范数，逆方向共轭实部非负，对角本身平方范数和，遂全部混合二阶导数为0。任选非零单项式，同一行正负指数不得同时非零，得 e=Σ|移位权|；无调和时仅得≤e。对应两个不同目录的 ExistsMonomialWeight.lean（WtDeg 与 HwHarmDeg），不把总调和消失直接解释为逐项消失。非齐次及 OfType 情形仍依真实 reduction_of/Swap、保次与最高权存在；联合线依 FockJointMultOfCauchy 的四块支撑、形状、显式非零 minor 乘积等，不以普通 Cauchy 分解代替带符号模型。
- RealData.Hyp：读取实际九项前件，d=a+a'、y=p+q、R=d−y、S=y、(P,Q)=(a−p,p)、(P',Q')=(q,a'−q)，n=(κ−d+2y)/2、m=(κ+d−2y)/2；奇偶及 κ>d 给 n>y、m>d−y。P+Q'=R、Q+P'=S，c2−c2'=c1、n+c1=m−c1=κ/2，四个严格量 n+2c2、m−2c2、m+2c2'、n−2c2' 分别严格大于 a−p+q、a'+p−q、a−p+q、a'+p−q，均正。逐块识别 la_eq 的共同扭后权；在 Hyp 下数值义务已给纸面推导，实际几何参数供给仍需验收。
- prop:geoone-local-koszul-548：标准多项式坐标序列弱正则，经有限投射整闭包的平坦性与局部化保持；实际顶形式模块 B_mω 若 ω=0 则平凡，否则借域标量作用与局部环同构。共同零点的局部理想含全部坐标时接既有 Koszul 低次精确性；非共同零点有生成元单位，收缩同伦使全次数精确；普通局部化与上同调交换，极大理想局部判别给整体精确。对应 ExistsInv.yKE_of、PLocReg.locReg_of；后者 DtBasic、ValBasic 形参未用。RYFT 用两个有限生成子代数并生成及整闭包有限生成。实际 LG/OmLoc 仍需函数域分式模块的局部化识别、LocForms 及共同零点局部环等式/生成理想成员供给；不以抽象判别冒称几何列闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。本轮实际核读（含关键证明段）相对 src/Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration：CoreSupp.lean ab1bc95d2b4b623b8c2f213bbadd4f8d1f86d50f、CoreDefs.lean ff3f8db14ffd4d716d70ec8423e56f9cc35726d4、CoreComb.lean 766610a7fcd343cae399722f73e5d587cff27719、CoreHarm.lean e870fb65e05362cf978242fa83aec7c5ae26b8a0；src/ReciprocityTheory/ThetaSummability/RealCoinvariants/Numbers.lean 68fa0625de65929b888185dbe32f01592a2e7db8；src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion：FockWtDeg.lean d98f7e86b816a12b2037bf90861f95792ff97257、FockOneDeg.lean 031dac68e9c50d977dc89d93d4d328bca299329f、FockJointMult.lean a34e8fd9888163f0f887ede563695e993c554ce6；src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula：FockWeightDegree/ExistsMonomialWeight.lean 12c50baef52def8455dcc456e1f042dcecb90150、FockDegreeOne/OneDegOfHalves.lean f527000e66fe082d4c206a55a1264401820a26d1、FockOperatorsKernel.lean 419a3696f0dceb8e9e6491844de6c4933223e679、RedOps.lean 511fba84f9554fa6c12eaae794cdb625764c238d、ExistsMonomialWeight.lean d8be947095f92a08a2075727581ca9da2c3d5202、HighestWeightExists.lean 9ae25ae0edb2d8c5cf487cd85eddb2877f81cfc8、FockJointMultiplicity/FockJointMultOfCauchy.lean 97ad048e4f50dee3e140218b2a6572645b207b2f、CauchyFin.lean 9d55e7907006df16445b3e1d487a04eddd3cbd58；src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality：ExistsInv.lean 7e79138dad5a670490b6582286c0e378fe1f0f81、PLocReg.lean 6945aa38e0e26d8431d8df7791509504b737dfcc、IntegralClosureFiniteGenerated.lean bf52f3bba41a844dc017c7a02ebd1bbf2cb02071。
- 静态质检：原8个编号章、340个文件内标签唯一、3个新增命题与3个证明环境配对、2处新增引用均有定义，新增7024字符。I 维持终端纸面归约，II/IV 真实估计与窗口未闭合，III/V 本轮推进条件链；下一轮聚焦实际 Fock 联合线、几何 LG/OmLoc、LocForms、群侧轨道、RadMax/JoinTri、VacInert/SphFun。第211章反例保留；整本 XeLaTeX、Lean 内核证明项可达性、公理审计、精确文献编号及独立专家复核仍未验收；不重复本轮已重构的初等代数及正定性，不提交未经验证 PDF/log，不宣称无条件 GRH。


### v0.245 — 联合最高权线与几何局部化识别（2026-11-25）

- 基线 ad66ea767be05bbc9088479d1988be4c9b054390；正文提交 0b9df58f81e293b2f882b5db7a87a5ee29e9ad93，blob 1c742e0a6cda05cc2cd479b1517c170bfc1a2ee6。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-joint-line-548：联合最高权各非零齐次分量由两侧最低次数等式强制同次；单项式上两侧对角公式及三角不等式取等号，逐行逐列给正负支撑纯性及零权空支撑。正段取块首，负段取块末且行列同时反序；四活动矩形内实际带符号极化分别化为普通行/列极化，保持固定多重次数。四矩形在前导主子式非零的稠密开集同时作不交换行列的初等消元；极化零性给变换不变性，限制到矩形对角截面，非零性强制活动矩形方形及行列权逐项相等，至多一维。主子式乘积 F_λ=∏Δ_t^(λ_t−λ_{t+1})（空积1）给非零见证，行列多重次数望远镜求和，四块长度限制保证拉普拉斯混合导数逐项零；块间升高条件由正段前缀、负段后缀保证，恢复实际对角移位。四列表配对 u+=(a,0,b)、u−=(c,0,d)、v+=(a,0,d)、v−=(c,0,b)，长度约束逐项核对。对应源 MinDeg、IsBlockHighestWeight、CauchyFin、VarsZeroOfSupported.line_of、ShapeFromFacts、ShapeProdVarMatNeZero、ExistFin、JointMultOfSteps.exist_of 和 FockJointMultOfCauchy。纸面采用同时消元替代源逐块 peel，不宣称逐行内核重放；仅消费联合最高权情形，不重复一般 OfType。仍需实际 Fock 公式、块内降序及同一参数供给；多项式非零不自动推出 theta 商中非零，保留 Nontrivial ThC 与 th_gen_harm。
- prop:geoone-fraction-local-548：B 有限型复整域、N 为函数域向量空间中的 B 子模块，分式模块 locM 等于 {x:存在 e(b)≠0 且 bx∈N}。真理想 I_x={b:bx∈N} 由弱零点定理找到杀 I_x 的复点，故逐点成员推出整体成员。边界原像有限个分量可取同一分母，微分 L 线性，故局部边界判别回到整体；生成元像的和同理。LG 不要求原模块有限生成，修正 v0.244 的适用范围。OmLoc：对 c、v_j 取共同分母 b，b²dv_j=b d(bv_j)−(bv_j)db，清除 q 形式的分母 b^(2q+1)，评价非零。反包含用分母逆元。对应 ExistsPt.lG_of、POmLoc.omLoc_of，保留函数域内形式的像，不假设任意 Kähler 微分注入函数域。
- prop:geoone-local-form-span-548：标准 A=ℂ[t_1,...,t_d]，B 有限 A 代数且原点纤维约化，直接引用约化 Artin 环为域直积及弱零点定理，局部化保留对应复点的一个因子，极大理想由 t_j 生成。有限型给一阶形式模块有限生成，dw=Σa_jdt_j+Σt_jda_j，Nakayama 得由 dt_j 张成；外积多线性和交错性给各次数递增子集生成。对应 PLocMax.locMax_of、PLocOne.locOne_of、PLocForms.locForms_of；不假设外积线性无关，不由一般整闭包自动推出约化纤维。结合 v0.244 的平坦/投射正则性及 Koszul 同伦，YKE 仍需真实有限覆盖、投射、hred、共同零点环等式与坐标理想成员；LG/OmLoc/LocForms 抽象识别不再重复。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。核读关键证明段，相对 src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/FockJointMultiplicity：ShapeProdVarMatNeZero.lean 203cba359b8a1eb2662928b43e453c0b02520643、ExistFin.lean e6f243c596b60c73de3af624d2d450999214e02d、LoweringPartRightActionInlInr.lean 6d8c0d49cc91f7e37d1e864a12a15ef31b6d183f、CauchyHWOfShape.lean 0c1c3770f60658f9855b4e336333248a520a24d8、CauBFin.lean 5b44841d61db09ee1d233af4c046a40d7e88c35f、CauchyHighestWeightOfShape.lean ebf5ce9cb46dd9fd16cdf2e2613c5b1646a05deb、VarsZeroOfSupported.lean 6182bc6103e62a80071d34222f4e8ae11e0a0965、ShapeFromFacts.lean 24a48299cd186de4e3d4f7e1f68a5bbe6691bcbc、GlobalTheory.lean 6d18146ac7a5f2e21b43e2eab7900fc8ca48d54f、JointMultOfSteps.lean d00d304cf65cb0c26354494a8a4cef5dad9444a8、MinDeg.lean bad3b0a5bdc8226fe19f80efddf1fd6d2d76022c；IsBlockHighestWeight.lean 的 cover_by_blocks/HypA 由源码搜索定位（未全文件核读）。相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality：ExistsPt.lean ccdf88bca50bdb91f03efcbb5f12b9156d809972、POmLoc.lean a0318798f9f46b240be66018c750956d4495d3f8、PLocMax.lean a6ad798d246c6d8890df8a026e9ae6d18e4edc49、PLocOne.lean 17db0c4b66185827d64500998c6ecad9b2cc3839、PLocForms.lean ce841b7fdce9bebfe677c0aa74384a9ff1583c3d。
- 静态质检：原8个编号章、343个文件内标签唯一、3个新增命题与3个证明环境配对、2处新增引用均有定义，新增正文6878字符。I 维持终端纸面归约，II/IV 真实估计与窗口未闭合，III/V 推进必要条件链。下一轮转真实 ThC 非零性、RadMax/JoinTri、VacInert/SphFun、Y0/Y1、PtT/PtG 与群侧轨道计数；不再扩张已重构的联合线、局部化清分母、Nakayama 等抽象机制。第211章反例原文保留；整本 XeLaTeX、Lean 内核重放、反例证明项可达性、公理审计、精确文献编号及独立专家复核仍未验收；不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.246 — 实处 Theta 商非零、根基消去与惰性球形匹配（2026-11-25）

- 基线 c35dda9d7e41fe0413964b0924b347466ea385b0；正文提交 302d47e45b0dd9e30b1e0c89dcc60552e2eb8cb9，blob 73cb309db3e27a69163f0736f0a16bfe5275cb4a。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-real-nonzero-548：以两个半 Fock 模型 A=Pol(p,q,r,0)、B=Pol(p,q,0,s) 的变量分拆及第一群作用相加，θZ=JZ^tJ、ρ_B^∨(Z)=c tr(Z)I−ρ_B(θZ)，实际实系数、带符号伴随及实迹参数给对偶作用。起始向量 x、jy 有相同块内标量并被左下跨块单位杀掉；右上词张成的图 R 由 Lie 交换式保持，按词长移伴随归纳得 ||x||²⟨v,v'⟩=||y||²⟨u,u'⟩，第一投影单射，得交织 Ψ₀。半模型中各矩阵单位保次/升2/降2，齐次循环空间逐次有限维正交分解，代数补稳定，延拓 Ψ；b(u,v)=⟨jΨu,v⟩ 为双线性且 b(x,y)=||y||²>0，消去迹角色差，非零泛函下降。正侧 x,y 分别为 p 阶、q 阶主子式的 n、m 次幂；负侧为 q 阶、p 阶尾部主子式的 n、m 次幂，空积1。正侧原半模型权 (n+r/2,−r/2)、(−s/2,m+s/2)，负侧 (r/2,−n−r/2)、(−m−s/2,s/2)，和均为相应 c；混合降低逐项为0。消费 v0.244 数值条件，供给 ThV、ThV' 非零；不据此宣称全局积分非零。对应 CorePair.pair_pos/neg、CoreGraph.graph_sub/map、CoreProj.proj_gen、CoreNonv.nontrivial_of_pair、CoreDelta.nontrivial_of_form。
- prop:theta-radical-separate-548：此前 Casimir 分次单射下降及 K∩L=0 给 C−λI 在每个 K∩F 上可逆，故 (C−λI)K=K；块内 Casimir 对带符号伴随的半双线性形式 β 自伴，先得 β(K,f)=0，再由循环性及稳定性得 β(K,G)=0。不要求 β 半正定或 Hermitian；λ 实不可省。有限列表取各稳定有限空间的最小多项式 p_i，q(t)=∏p_i(t)/p_i(λ)，q(C)f=f、q(C)x_i=0，循环生成代数元素 U 送 f 到目标，T=Uq(C)。对应 ExistsGreatestProperInvariantSubmoduleOfSide 的根基消去与 LocalPoly.side_nil；One/Two 拉回原多项式，双侧消去迹差、实扭项相消，Two 的等式仅模迹差 Z，不写成原空间严格消去。
- RadMax：实际 FockEx、PolRange 满射，LieFirst/LieSecond 及实 Lie 代数复化给双侧迹差消去与矩阵单位带符号伴随。逐因子形式切片给 R=Σ含 K_w 因子的张量子模包含于根基；有限张量简单商给任何包含根基的稳定子模二择一，满射传回。JoinTri：不能假设 ThetaSubInf 包含 R，只含迹差因子 Z_w。若 Q+R=全空间，分解固定循环纯张量为 q+r，记录 r 的有限列表 K_w 因子；Two 同时送 f_w 到目标模 Z_w 且消去列表模 Z_w，望远镜展开与 Q 稳定给所有纯张量在 Q。故真 Q⊆R，两个真子模之和不可能为全空间；原像和的传递使用实际 Φ 单射及值域等式。对应 FockSecondActionMatrixUnitEq.radMax_pair、TensMax.tens_max、LocalPoly.two_of、TensJoin.tens_join、JoinTriOf.join_pair。真实 Lie 导数与积分接口及几何参数供给仍待独立验收。
- VacInert：实际光滑局部模型的紧群稳定子开放且有限指数，有限平均线性由共同细化给出；第一群平均模增广子模不变，Howe genW 给真空轨道生成；第二群平均由 genX 化成真空标量模增广子模，乘回指数得未归一化有限和。对应 ExistsFixedSum.isVacSph_of；实际 HoweDuality.howeInert 消费 fix_of、gen_of、locDataV/V'、inert_ctx、unrAt_div，尚需核验局部晶格生成。
- prop:theta-spherical-index-548：U=PK、H=P∩K，P/H≅U/K；T=KhK/K 有限，H 双陪集分块大小 n(p)=[H:H∩pHp⁻¹]，函数限制 P 为角色且 H 上为1；KhK=Kh⁻¹K 给双陪集反演闭合，f(p)f'(p)n(p)=n(p⁻¹) 推出 n(p)f(p)=n(p⁻¹)f'(p⁻¹)，求和除同一陪集数。对应 FunCount.count_core/countSt。FunAsm.exists_form 对第一群不变且真空值非零的 l₀ 取归一化第二紧群平均，保持增广消去、紧群不变和真空值1；可代数延拓出光滑空间，不在非光滑空间假定有限平均。FunAsm.sphFun_of 实际共同 Iwasawa 数据 m,C_y 及 evVac 两泛函，SiegSt/CharSt/ModSt 给 f(p)=β(z)R_u^(a/2)、f'(p)=α(z)R_u^(a'/2)、αβ=1、a+a'=2m、n(p⁻¹)=R_u^m n(p)，精确方向核对。CartanSt/FinSt 给反演闭合及有限指数。仍待真实 evVac、EvInvSt、SiegSt、ModSt（测度归一化）、晶格生成等供给；未声明实际 SphFun 全部验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读关键证明段，相对 src/Development/WeilBound/CoreStatements/GaussianSeminormBounds/RealSeminormFiltration：CoreSide.lean d2b579843f0d613b6155063d1f07565f86bd5baa、CorePair.lean 88fdf3bcf65f9b845590dc589d541a95b84676cd、CoreNonv.lean 97b4a3d8ff89e5953553de35c181a36dc3130ae0、CoreGraph.lean ed39001d6087e726ad0a9af406ed4431d8fb27fc、CoreDelta.lean 110821427f53b64eb50b236e3bb5866f8f5c7bca、CoreProj.lean a06b3457496716698b4719233f21fe40b8192c4d。相对 src/Development/WeilBound/ThetaLifts：CartanFactorisation/UnitDef.lean acd92cc9fcf6a65847e542c049d85b963127166e、ExistsGreatestProperInvariantSubmoduleOfSide.lean e28d1139f119475da5d05e7db3fa059754975d5e、FockSecondActionMatrixUnitEq.lean 29db4a51112bddb5316c8e9eb84417500c6308b0、TensMax.lean 51ace7a5d403a8c5f34243b1d880a65851834132；Reductions/LocalPoly.lean eb7af635b3021f517fceea74df49ad50f48aa2c7、TensJoin.lean d4feffd00cc988af1b49e9d18e21d1d2c3913f4c、JoinTriOf.lean d35deb369b4ad8ee462dc7cb2ad5f6da761f1426；SphericalLattices/HoweInert.lean fa2a7e6a9cf0c13953cd00814f16d9abbb9b6b3a、HoweDuality.lean b26d4bae1862ceb37d3ef3389db203128689734b、ExistsFixedSum.lean 62bd453d5d73a375b3b585d5cf80b5f4cc5a9acf、FunAsm.lean 7830a2f0c8a97e80f45fd8284e42296307a929bd、FunCount.lean fa65be1a0e67dfa60c873f5727a692aec64a420c。
- 静态质检：原8个编号章、346个文件内标签唯一、3个新增命题与3个证明环境配对、1处新增引用存在，新增正文8653字符。I 保持终端纸面归约；II/IV 实际估计/窗口未闭合；III 保留 Y0/Y1、PtT/PtG、几何与群侧轨道；V 推进实处非零、根基和张量消去及球形平均/指数条件链。下一轮转实际 evVac/EvInvSt/SiegSt/ModSt、局部晶格生成、几何参数及分析接口，不重复上述代数机制。第211章反例保留；全文 XeLaTeX、Lean 内核重放、终端证明项可达性、公理审计及独立复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.247 — 惰性处评价非零、模函数与晶格轨道下降（2026-11-25）

- 基线 df2761e532578aad9a68dda6beb70c1a17b4b58e；正文提交 f32a8ac79c7a1720c50c06ead90fb8f96ae4a0fe，blob 78af750b0cf88c6a82f9e054a0ae249a60899708。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-lag-evaluation-548：实际 Schrödinger 作用 T(a,b)φ(x)=ψ(x·b+a·b/2)φ(x+a)。各向同性 A 的第一坐标像参数化为 jt，选截面 (jt,σt)，相位 g(t)=ψ(jt·σt/2)，泛函 ℓ₀(φ)=∫g(t)φ(jt)dt。相位恒等式及 Haar 平移给不变性；用线性左逆和紧开补方向构造 Ef，满足 g(t)Ef(jt)=f(t)，故非零。若 A 为 Lagrange，垂直核等于 U 的正交补，非平凡角色分离 U 外点，有限紧开分割消去限制核；剩余平移不变泛函由紧开陪集细分唯一到标量，不假设连续性。真空值非零：互补 Lagrange 分裂自对偶晶格，b 在晶格内时真空标量作用，晶格外由自对偶找非平凡相位，分裂出 A 内固定真空的 a'，Weyl 交换关系迫使评价零；若 ℓ(s)=0 则所有真空 Heisenberg 平移取值0，引用经典局部 Schrödinger 代数不可约性（源 EvlLoc.cyc）得矛盾。对应 ExistsInvariantForm、EvlLoc.line/core/cyc、EvlMain.evVac。EvlBridge 的 lagr、space_split、lat_split、isEvAt_iff 与 EvlDual 的 Hermitian/迹对偶框架给真实接口；自对偶性须对所有整数倍检验角色，不只有限框架本身。实际 Iwasawa hAd、对偶框架仍需独立验收；不由任意真空非零直接得评价非零。
- FunEvInv.evInvSt：locPairEx 与 locChar_one 给实际 χ_W=1，经 Darboux 转入 LinearAct.dbl_fix/ weilB_fix；一维评价线给标量角色，双模型非零平均及稳定子角色平凡性消去角色，固定第二盒函数因子后用非零比例传回。FunSieg.siegSt：SiegelTransport 对双模型换极化框架、应用 hrule，以 φ⊠conj(φ₀) 消去非零 conj(ℓφ₀)，得到 χ_X(det t)|Norm det t|^(n/2) 的原模型公式；零泛函情形单独处理。局部同一 t、det 非零与 norm u 的识别不可省。真实双模型 hrule、非零平均、稳定子角色平凡的证明体尚待验收，未宣布 EvInvSt/SiegSt 闭合。
- prop:theta-local-modulus-548：非分歧二次 L/k 的双曲酉群 Siegel P=N⋊GL_m(L)，N 为反 Hermitian 矩阵 k 空间，维数 m²；Levi 共轭 X↦AXA* 的 k 行列式绝对值 δ(A)=|Norm det A|_k^m，逐对角与非对角坐标计数，初等变换幺幂、置换有限阶，Gaussian 生成。左 Haar δ(A)^(-1)dX dA，Levi 共轭伸缩 δ、幺幂共轭保持测度，H=P∩K，I=H∩pHp⁻¹，n(p)=μ(H)/μ(I)，n(p⁻¹)=μ(pHp⁻¹)/μ(I)，故 n(p⁻¹)/n(p)=δ(A)。均匀元 A=ϖI_m：共轭整幺幂晶格变为 ϖ² 倍，秩 m²，n(p)=q^(2m²)、n(p⁻¹)=1，q 为基域剩余域基数，|Normϖ|=q^(-2)，无需剩余特征奇数。对应 OrdDetUniformizerImageEq.locMod_of、IntMFromBlocks.zCount、RelIndexTransport.modSt_of，纸面直接行列式替代源正角色生成论（OneAddNe.gen），不倒置 relIndex。真实 ChartSt 的整框架、P/K/Levi det 运输及 sbClass.modu 的 Haar 归一化仍待核对。
- prop:theta-orbit-height-548：代数直和的至多一维线按 K 轨道分解，不变向量的非零轨道有限且不变空间至多一维；若 S 中向量给非零指定轨道顶项加严格低高度项，则轨道投影保持不变性，强归纳消去低项，推出 S=V^K。对应 RhoMemOfMkEq.fixed_mem_span、invariant_mem_of_orbit_height_separation；实际指标为矩阵模整矩阵，latIdx 在整平移及整群作用下不变，真空同余线只差非零相位。step 的真实两项待验收前件为 exists_int_gram_of_fixed_alt（不变轨道给整平移 l 使 (x−l)JS⁻¹(x−l)* 整）及 exists_conjugateModel_extremal_dual_parameter（整 Gram 给唯一指定轨道非零顶项及低 latIdx 项）；仅核对声明与调用方向，未核读其完整证明体。仍须真空平移类独立性、LocData 的真实张成、另一半模型交换及 GenOf 局部嵌入运输，不声明 HoweInert 已闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。核读关键证明段，相对 src/Development/WeilBound：CoreStatements/LocalThetaKernels/EvlMain.lean 70e00ddcb0427681edeffc485f9ebb2e0d84f867、EvlLoc.lean e0406993d4761cbf0eeb3a644d71e2340f0890cb、EvlDual.lean daa7eed370499ee4e6c84c100011306bdc8f013d、EvlBridge.lean a4032a956f04d6518201c8306c9dcb8af15f8e13；CoreStatements/CompactAveragingSplitting/EigenvectorLifting/LinearAct.lean 3363e3bfee3bbd2c3709bce7752107a412e2e59a、SiegelTransport.lean 1b2b195cad6db149387f39e04e77a256b8801342；ThetaLifts/SphericalLattices/FunEvInv.lean 5ae78b7a15f432b4ed65359cd6335d40e3e5f3db、FunSieg.lean 25129c0a77f468fb3a96d6a18dbfeb0bfa4f3d49、RelIndexTransport.lean 597bdb90a1db1dd4fdc5e563be19060be1b0cf47、GenOf.lean bd1d79c4b6e04771e9cb41a72cf82529e92192d9、OrdDetUniformizerImageEq.lean 7ecbc549595970c61fd9d21ecc7dcc148bbb5d4d、OneAddNe.lean 5f2ea1a8be83ae333305c32da131458bfb02577a、IntMFromBlocks.lean 9c2200c853bf19b841454982bcc368e556d99650。相对 src/Development：AutomorphicSpectrum/Proofs/MembershipProofs/ExistsInvariantForm.lean 8c4ded19b3a91ffaf50b1931ccf2b18ea7fb0a3d；AbelianVarietyTheory/Proofs/SatakeParameters/RhoMemOfMkEq.lean b3342db948092895e470a5c6a115c4f6c888d6bf、FixedMemOfOrbitHeightStatement.lean 3e06a75f394be03a1e9cca4b701734ef4414d93b、ExistsIntGramOfFixedStatement.lean f0070d80737362e1c068433eb41cdd77646bf38d、ExistsConjugateModelExtremalDualParameterStatement.lean 579d966665c52f3c42d4b0fbc2bec5d235a70a0e。
- 静态质检：原8个编号章、349个文件内标签唯一、3个新增命题与3个证明环境配对、1处新增引用有定义，新增正文8332字符。I 保持终端纸面归约，II/IV 实际估计与窗口未闭合，III 保留几何与群侧轨道义务，V 推进评价、模函数、轨道下降的条件证明。下一轮聚焦实际整 Gram、极端轨道顶项、双模型变换及 ChartSt，或第三板块实际几何供给；不重复本轮 Haar、相位、有限轨道归纳。第211章反例保留；整本 XeLaTeX、Lean 内核重放、证明项可达性、公理审计、精确文献编号及独立复核仍未验收；不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.248 — 实际整 Gram、有限角色投影与极端轨道项（2026-11-25）

- 基线 dec12c82b1eaf0a76d558d8aa952926a3fb691d1；正文提交 ba9cea350d60e1f98ffe92f9a44e7f8c10a955aa，blob a21ad688149824edfb9f15bcab2e80016954c751。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-gram-phase-548：真实 Weyl 半相位 β(x,y)=(locH(x,y)+conj(locH(x,y)))/2，locH=δ tr(Ay*Jx)。整平移固定非零真空，模整矩阵同类平移向量差非零相位；不同类由整晶格自对偶性及特征角色独立性给独立线。非零轨道不变向量在每一轨道坐标非零，稳定子逐点固定线，故 hx−x 整时 ψ(β(x,hx−x))=1。小反 Hermitian C 且 Cx 整，Y=J⁻¹C、Z=Y/2、P=(I−Z)⁻¹、u=PZx 整；Cayley h=P(I+Z) 为整酉矩阵，hx−x=Yx+Yu，locH=−δ tr(CG)−δ tr(Au*Cx)。后项及其固定域半迹整，前项在固定域，消去后得 ψ(δ tr(CG))=1。对应 LatticeModelVacuumTranslateClassesIndependent、HeisenbergTranslateFixedIntegralUnitary、CayleyTransformTrivialPhaseSkewHermitian、ExistsIntGramOfFixed。保留真实 LocPair.odd、δ 单位、非分歧导子、整可逆 JS/JT 及协变；不能因上一轮模函数适用于剩余特征2而取消 odd。
- prop:theta-gram-complete-square-548：整基变换 x'=PxQ、A'=Q⁻¹A(Q⁻¹)*，C=P*C'P 保持相位；减整矩阵的 Gram 交叉项经 Cx 整及反 Hermitian 性给整迹。直接引用 DVR Smith 标准形，化为矩形对角 D=ΔE，活动对角为 ϖ^(-a_i)、非活动 a_i=0。令 A₀=EAE*、G_D=ΔA₀Δ；m=max(a_i,a_j,1)，C=δϖ^m(bE_ij+conj(b)E_ji)，含 i=j 两项，整迹对偶推出 ϖ^m(G_D)_ji 整；若 a_i≤a_j 则活动项 ϖ^(-a_i)(A₀)_ij 整，非活动为0。t_ij 按 (a_i,i) 字典序选1、对角1/2、其余0，W_ij=t_ijϖ^(-a_i)(A₀)_ij、Z₀=WE 整，DZ₀*+Z₀D*=G_D，l_D=Z₀A⁻¹ 整，(D−l_D)A(D−l_D)*=Z₀A⁻¹Z₀* 整，逆基变换 l=P⁻¹(U+l_D)Q⁻¹。对应 ExistsIntegralGramOfPhaseConditions.gen、CompleteSquareDiagonalNegPowUniformizer.square_diag，纸面完整给出两个变换及配方；源整迹对偶用非分歧不同理想为1直接引用，未验收全书文献编号。结合前命题在真实 LocPair 前件下消费整 Gram 分支，未循环调用 Howe。
- 实际 latIdx 是 I(z)=[O^n:K_z]，K_z={u∈O^n:zu∈O^(n')}，非最大分母。清分母得正有限指数；整平移与整可逆左乘不变，K_x⊆K_y⇒I(y)≤I(x)，等号即核相同。对应 MatrixLatticeIndexIntegralTranslationInvariance、MatrixLatticeIndexLeOfIntegralKernel。prop:theta-gram-projection-548：有限代表集 Y 含 x，类互异，有限加法群角色 χ_y；若所有 v_b=Σχ_y(b)ρ(y)s 在真空轨道张成，角色正交取 v=|B₀|⁻¹Σχ_x(b)⁻¹v_b，恰筛 GramEq；分离低 I 项，等 I 项由整酉轨道识别同轨，x 系数1且线独立、非零，故顶项非零。对应 GramClassTranslateSumMemSpanSelfDualLatticeVacua、ExistsConjugateModelExtremalDualParameter.gramClass_orbit_mod_lower，与 v0.247 高度归纳直接衔接。
- 实际顶项仍需 selfDual_lattice_of_integral_gramMatrix 给 HomA、交、和公式；GramSep 的格族给同一 Y、B₀、各自对偶格及整平移 l(b,y)、角色乘法与精确 GramEq 分离；格内完整代表平移和固定、格为 gL_S 及原真空固定线一维后传回 v_b∈S。等高度用同一初等因子基 V、正指数 a_j 下 z_j=xVϖ^a_j e_j、z'_j=yVϖ^a_j e_j 分别模ϖ独立（反证除ϖ后违反核条件），源 GramClassElementaryDivisorColumnsCongrStatement 确认模ϖ^min(a_i,a_j) Gram 同余方向，仍待证明体；不同模数整 Witt 延拓给 hz_j−z'_j∈ϖ^a_j O^(n')，除去非零幂及乘 V⁻¹ 得 hx−y 整。不可用普通域上 Witt 定理替代。剩余自对偶格构造、GramSep 角色分离、带模数 Witt 延拓及 GramEq 的实际同余证明未独立验收；不声明极端轨道/Howe 生成已闭合。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读关键证明段，相对 src/Development/AbelianVarietyTheory/Proofs/SatakeParameters：ExistsIntGramOfFixed.lean 8ac2589c0fe566eaa95ce90405f9b7a021d3bc57、ExistsIntegralGramOfPhaseConditions.lean d903523d5f39ab0bf26f71fb3a0c597fa65c5e8c、CayleyTransformTrivialPhaseSkewHermitian.lean c5cdf1ecbfe12f876b91c93ef801377f5a941c33、HeisenbergTranslateFixedIntegralUnitary.lean 01520953e96c3c37c3ce52162df5ec613e0ffd25、CompleteSquareDiagonalNegPowUniformizer.lean 7333bd3ddaf12b8d3ddb385e3917250ddf91b8d6、LatticeModelVacuumTranslateClassesIndependent.lean 4e3737445d54375ed0f0d06555f75ec1b51b0d67、MatrixLatticeIndexIntegralTranslationInvariance.lean 1fcc80737fa1463fd877a83a1b2d9bf9983ccdc2、MatrixLatticeIndexLeOfIntegralKernel.lean 1872b96973aeb73007d0d280de9192bc3ae802fd、ExistsConjugateModelExtremalDualParameter.lean 28be4296f6614277ed357b506538e4f8724d0f3f、GramClassTranslateSumMemSpanSelfDualLatticeVacua.lean cc42556c714b76a8d3546ac92ad5b2230442716c、ExistsIntUnitaryOfGramClass.lean 10a7850b6023ab3e7bd6de5f9af94d2ce22030d6；仅核对接口声明 SelfDualLatticeOfIntegralGramMatrixStatement.lean 4bfb09c4faaa7589956ac1db70dece9d4ffdb133、ExistsGramClassRepsSelfDualLatticeGroupStatement.lean 59d8e2a29906826c6e7916d25447aa4bd2111902、GramClassElementaryDivisorColumnsCongrStatement.lean 176c99566c9fa078fd2250e8b1b52a55cc9b4ba3。
- 静态质检：原8个编号章、352个文件内标签唯一、3个新增命题与3个证明环境配对、3处新增引用有定义、aligned 环境配对，新增正文8368字符。I 保持终端纸面归约；II/IV 实际估计与窗口未闭合；III 同名 y0_of/y1_of/ptT_of/ptG_of 搜索未命中，未据此推断不存在，保留真实几何供给；V 继续收束整 Gram 与轨道顶项的真实前件。下一轮优先实际格族、Witt 延拓、双模型公式及第三板块几何供给；已重构相位、配方、有限角色正交、指数与高度机制停止重复。第211章反例保留；全文 XeLaTeX、Lean 内核、公理审计、证明项可达性及独立复核仍未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.249 — 自对偶格族、角色分离及整 Witt 延拓（2026-11-25）

- 基线 c908b9d7d226f5d6a2f85790b03aafaeabc8b7c1；正文提交 7c552a67b683e705b972fd560308ac2b1136c318，blob b0b83c921befb55dad0ce86015ab942b0940a3c9。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-selfdual-gram-548：S、T 自对偶，U=x†T，N=K_x=S∩x⁻¹T；整 Gram 给 xU⊂T。取 M=N+U 为全格；(S+U)#=N、N#=S+U，M#=(S+U)∩x⁻¹T=M（分解 s+u 并利用 xU 整）。得到 M∩S=K_x、M+S=S+U、yM⊂T 当且仅当 HomA；DVR 自由基 M=aS，a*JSa 及逆整为实际 SelfDual。不假设 x 满秩，不对非满秩 U 单独作双对偶。对应 SelfDualLatticeOfIntegralGramMatrix.selfDual_lattice_of_gram_int、SelfDualOne.adj/HomA/SelfDual。
- prop:theta-gram-family-548：D=Λa⁻¹，取 D/(D∩Λ) 的有限代表 Y 含 x，不假设 Λ⊂D。Smith 基 m_i 使 K_x=ΣOϖ^e_i m_i，活动列 F 取 e_i>0；G、G0 分别是反 Hermitian 矩阵逐项模数 max(e_i,e_j)、e_i+e_j，有限商 B₀=G/G0。取代表 Γ，E=FΓF*JS、k_b=I+E、a_b=k_b a、l=y(k_b⁻¹−I)。a⁻¹E、Ea 整，E 小且 E*JS=−JS E，k_b 整可逆；a_b*JSa_b=a*JSa+(Ea)*JS(Ea) 整且行列式单位，故自对偶，不假设 k_b 酉。yE 整给 l 整，右乘 k_b⁻¹ 搬运同一代表集至 D_b/(D_b∩Λ)。Φ_y=(yF)*JT(yF)，w=δ tr(ΓΦ_y) 固定域；locH(y,l)−w=−δ tr(JS⁻¹(yEk_b⁻¹)*JT(yE)) 整，固定域半迹仍整，故 χ_y=ψ(−w)。G0 的逐项迹整给代表无关及角色乘法；用 δϖ^max(e_i,e_j)(tE_ij+conj(t)E_ji) 测试、整迹对偶及 δ 单位，等角色当且仅当 ϖ^max(e_i,e_j)(Φ_y−Φ_x)_ij 整。零指数列配对自动满足；全 Smith 基展开 c conj(α_i)α'_j 可被 ϖ^max 整除，故等价完整 GramEq，反向取 c=ϖ^max。对应 Gam0、ExistsGramClassRepsSelfDualLatticeGroup、IntegralGramCorrectionSkewHermitianMaximal、SelfDualOneAddSkewHermitianMulLattice、VacuumPhaseSubTraceMemIntegers、GramClassEqOfSigmaHermitianFormBounds。保留奇剩余特征、真实角色导子与整迹对偶；无循环使用 Howe。
- 真实真空运输：D_b 内 locH 整且半迹整，Weyl 作用严格加法；完整代表和被 D_b 固定，整修正相位给 v_b=Σχ_y(b)ρ(y)s。非分歧二次整可逆 Hermitian 形式以非零范数模ϖ向量逐次正交分裂、单位范数满射归一化，得整单位正交框架，对 a_b*JSa_b 和 JS 比较给 a_b=g_b k。实际协变将 v_b 拉回原整平移固定线，真实 LocData 张成与 v0.248 独立性给固定线 Cs，故 v_b 在另一酉群真空轨道张成。对应 VacuumTranslateSumSelfDualLatticeFixed、SelfDualLatticeEqUnitaryMulIntegralGL、GramClassTranslateSumMemSpanSelfDualLatticeVacua；真实模型 LocPair/LocData 前件仍需验收。
- prop:theta-witt-variable-mod-548：两族模ϖ独立整向量，Gram 差模ϖ^min(a_i,a_j)；直接引用有限域 Hermitian Witt 延拓（允许退化子空间），得模ϖ酉矩阵，任意整提升 g₁ 后 Newton 右乘 I−ϖ^j J⁻¹D_j/2（D_j=(g_j*Jg_j−J)/ϖ^j）消去首阶，2j≥j+1，完备极限整酉。不同精度逐层：活动 a_i>k，z'_i=v_i+ϖ^k w_i，Gram 展开给模ϖ反 Hermitian 相容性；扩充活动独立族为基，构造反 Hermitian 形式 Cbar 使 Cbar vbar_i=Jbar wbar_i，以 (C₀−C₀*)/2 整提升；X=J⁻¹C，Cayley g=(I−ϖ^k X/2)⁻¹(I+ϖ^k X/2) 精确酉且模ϖ^(k+1) 为 I+ϖ^k X，修正活动列而不破坏已完成精度。对应 IntegralWittUnitaryModUniformizer、UnitaryGroupHenselStepFamilies、IntegralWittTheoremModUniformizerPow。GramClassElementaryDivisorColumnsCongr：GramEq 取 c=ϖ^max、m=Ve_i,m'=Ve_j，再乘ϖ^min，由 min+max=a_i+a_j 得缩放列精确模数，整 Witt 给 hx−y 整。消费 v0.248 的角色投影和 v0.247 的高度下降，单侧固定空间生成在实际 LocPair/LocData 前件下得到纸面重构。另一侧 hermitianAdjoint swap、GenOf 的 adelic 运输及真实局部数据仍未独立验收。经典 Witt 定理、单位范数满射、DVR Smith 正规形不重复证明，完整文献编号仍待核。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，核读关键证明段，相对 src/Development/AbelianVarietyTheory/Proofs/SatakeParameters：SelfDualLatticeOfIntegralGramMatrix.lean 54aaf9b714e9014bcd63ec48d86b4d81f0c99498、ExistsGramClassRepsSelfDualLatticeGroup.lean ab00ef49bc48429c432b69c1d81f2dbb0cd039ff、IntegralWittTheoremModUniformizerPow.lean 0fea58d36fb2dca30f0400acdff8f5477c6b9291、GramClassElementaryDivisorColumnsCongr.lean 8bc15058f6fdd3e9f1d3a086fbd79be7c6bf74f8、UnitaryGroupHenselStepFamilies.lean 693cea4553a7fe13fe0e655e511c4870c31c2002、IntegralWittUnitaryModUniformizer.lean d0f100081fbc841036e4d8ac4fecc7722acc69cc、Gam0.lean a6b1f86b04fbfdc96e8a719d1a4ab33e663be929、SelfDualOne.lean 8fd0fe416931d8fd260d99f3a4182e73e480ab95、SelfDualLatticeEqUnitaryMulIntegralGL.lean 85265ce2607415e1ae5b208c270f7646d52b7a55、VacuumTranslateSumSelfDualLatticeFixed.lean fbec3d824812e25b5efd553b6175b287155bd0f3、GramClassEqOfSigmaHermitianFormBounds.lean 2233ae78cdf5abf9ea9d17c5a312ad601a6b4ea4、VacuumPhaseSubTraceMemIntegers.lean 81f60f53dbd378135c165f994d4c687758708505；声明核对 ExistsSmithNormalFormGeneratorsExactOrdersStatement.lean 08b55262413ca927a705dcb290dca885bdb36d31、IntegralGramCorrectionSkewHermitianMaximalStatement.lean 5868820943221995551b26acd061e962b2a5809f、SelfDualOneAddSkewHermitianMulLatticeStatement.lean 6239837bbb02c3f1e9b459402961b7d300f301e9。
- 静态质检：原8个编号章、355个文件内标签唯一、3个新增命题与3个证明环境配对、3处新增引用均有定义，正文增加9196字符。I 保持终端纸面归约，II/IV 实际估计与窗口开放，III 真实几何供给开放，V 格族、角色分离、整 Witt、单侧 Howe 生成条件链收束。下一轮转真实局部模型来源、交换与运输、EvInvSt/SiegSt 双模型公式及第三板块几何供给，不重复格族与归纳机制。第211章反例保留；全文 XeLaTeX、Lean 内核、终端公理及证明项可达性、独立专家复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.250 — 两侧交换、局部作用运输及双模型真空归一化（2026-11-25）

- 基线 15bcc2ae5778cc3e0dd6ab9f3c8361478c194619；正文提交 31d503c46dbf2c35b75d1430089befa49c50e8fa，blob cfc71db1bd0d959f3db80c5263fcba70a36e1e70。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:theta-adjoint-swap-548：交换 S=JS、T=JT，A(X)=T⁻¹X*S、逆 S⁻¹x*T，双向保持整晶格；同时 δ→−δ，H(A(X),A(Y))=δ tr(YT⁻¹X*S)，取共轭、迹循环得到交换后的 H'，固定域半迹一致，故 Weyl 乘法传递。A(gXh⁻¹)=hA(X)g⁻¹，协变、真空、全部真空张成及同一非零真空的平移张成传递；消费 v0.249 单侧结果得到双侧 Howe 固定空间生成。对应 UnramifiedLocalDualPairSwapHermitianAdjoint.locPair_swap、RhoMemOfMkEq.howeUnram_holds。此处不能把 V/W 交换当成另一个 V' 的实际模型。
- prop:theta-acts-transport-548：统一补因子 R 取无穷处在0非零 Schwartz 与其余有限处整格指示，j_R(φ)(x)=φ(x_v)R(x)，R(λ_v(y))=R(0)≠0，读回 φ(y)=j_R(φ)(λ_v(y))/R(0) 给单射；Acts 对所有合法 Rest 成立，局部结果唯一，线性、单位、乘法及全局协变传递。不以局部存在性为任意线性算子自动性质。对应 RestWitness.exists_rest、ExistsLocalWeilOperatorsSupportedAtPlace.local_ops/acts_comp、LocalWeilOperatorNormalisesSchroedingerOperator.weil_normalises_schr。实际局部 Schrödinger 族由 X_m 支撑满射、Darboux 逆及逐坐标 λ_v 嵌入给 locCo X_m 满射；平移与角色乘法保持 Schwartz，直接引用经典 Schrödinger 代数不可约性给非零真空循环（不使用 Howe）。实际全局辛相位、局部性与 X_m 输入仍须核验。
- LocDataV/V'：核读实际组装。L=E_w、k=F_v，δ=conj(x₀)−x₀ 为单位反共轭元，base.inert 给 2 不在素理想及非分歧导子；局部角色为全局角色的支撑嵌入半迹，固定域上半迹等于原元素。支撑幂等 e_v=λ_v(1)，嵌入不是全局保单位，局部矩阵提升 (1−e_v)I+ι(g) 及其逆由正交幂等验证。LocDataV 的第一群框架共轭使用 g⁻ᵗ、第二群 h，变量 x 作用 hxg⁻¹；源 JS 为实际第一空间 Gram 逆坐标，JT 为 skew 空间调整后的 Hermitian Gram。支持满射、整格双向识别、辛形式半迹等式各有独立入口。LocDataVAlt 单独取 V' Chart、κ、局部 Heisenberg/Weil 作用及真空；不能由 V/W 交换替代。真实框架、原辛形式及两侧全局局部性证明体未全部独立验收。
- prop:theta-vacuum-character-548：双模型保持非零 S=Φ⊠conjΦ 的线，μ 为非零标量角色；正定幺正给 |μ|=1；对角积分 L(S)>0 与 hrule、非分歧角色在 det t 单位上取1给 μ(p)>0，故 μ(p)=1。反对角子群被 w₀ 共轭入对角子群，标量角色共轭不变；生成性给全紧群固定。实际嵌入只作用第一盒因子，消去非零 conjΦ 得原真空固定；若同时作用两个因子只能得 |μ|²=1，不能据此证明逐点固定。对应 LatticeStabiliserVacuumEigenvalueOneInertPlace、LatticeStabilizerVacuumEigenvalueEqOneInertPlace、DiagonalStabilizerDoubledVacuumEigenvalueEqOne、DoubledVacuumEigenvalueEqOneInertPlace；V 双模型用 β/α、W 用 β，V' 相应角色另核。实际双模型 hrule、幺正与盒相容字段是必要输入，未宣布全局存在性已验收。
- 标准整双曲格的群生成：奇剩余特征使 (u,u),(v,−v) 为整基，交叉 Gram 整可逆，化至双曲形式 [[0,I],[I,0]]。若 g 左上 A 整可逆，则 Y=CA⁻¹ 反 Hermitian，下幺幂 q 消去左下块，得 q⁻¹g 稳定第一 Lagrange。一般 g 先在剩余域对 L₀=g(U⊕0) 取 S₀=L₀∩U、第二坐标像 W₀=S₀^⊥，图 f:W₀→U/S₀ 的配对反 Hermitian；取非退化反 Hermitian 图 f₁，差 f₁−f 延拓至全第二坐标空间的反 Hermitian 形式，得上幺幂把第一投影变为同构。整提升 (B−B*)/2 后得 p 使 pg 进入大胞腔，g=p⁻¹qp'；不需要剩余域基数大于维数。原坐标 w₀=diag(I,−I) 交换两 Lagrange，adelic 仅在 v 支撑。对应 ExistsDiagonalStabiliserMulMemBigCellInert、DoubledVacuumStabilizerGaussDecompositionBigCell、InertPlaceLatticeStabiliserGeneratedDiagAntidiag、ExistsDiagOneNegOneConjAntidiagonalStabilizerMem；使用标准模型的直接证明替代源 admissible 矩阵技术，真实 skew 格框架及约定运输仍须核验。
- 实际真空：InertPlaceLatticeVacuumFixedAndUnique.phase_one 使用 θ 整且 θ+conjθ=1、2⁻¹ 整及格对 −θγ/2 稳定，再由自对偶给相位1；真实真空不是任意角色向量。固定线一维可消费此前平移类独立性与 Schrödinger 循环，非循环使用 Howe；双模型消标量后两紧群逐点 fix 所有真空。GenOf.gen_of 经 IsLocRep.pres/acts 与 Acts 唯一性识别 ωL(g,h)m=ω(ιSg,ιTh)m，整群像包含于 KAt，双侧生成的有限线性组合经相同真空及群嵌入传回，不需局部群到全 adelic 支撑群满射。HoweDuality.howeInert 另用 inert_ctx、unrAt_div、fix_of；真实 LocData 输入未全部验收。EvInvSt/SiegSt 不由紧群固定直接推出，仍需全群评价变换公式。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。核读关键段，src/Development/WeilBound/ThetaLifts/SphericalLattices：HoweDuality.lean b26d4bae1862ceb37d3ef3389db203128689734b、GenOf.lean bd1d79c4b6e04771e9cb41a72cf82529e92192d9、HoweInert.lean fa2a7e6a9cf0c13953cd00814f16d9abbb9b6b3a、LocDataV.lean 911819348768be0e9e594132645332c6ec670dc1、LocDataVAlt.lean c6b88c04afbe368bca7142d758c33f4fb662e661、HoweDefs.lean 5293745d29f4ba240a0e8a6debdafb3ec61d7974。src/Development/AbelianVarietyTheory/Proofs/SatakeParameters：RhoMemOfMkEq.lean b3342db948092895e470a5c6a115c4f6c888d6bf、UnramifiedLocalDualPairSwapHermitianAdjoint.lean 59d81174f277897ac3c00da38a4ef574e2de0d14。相对同 Proofs/DivisorProofs：ExistsLocalSchroedingerFamilyAtPlace.lean 42dc6dbec8729ceb2bfb520976e994703ddb5e28、ExistsLocalWeilOperatorsSupportedAtPlace.lean 00bfe1e9e147870b51f88910577714d33d9ae209、LocalWeilOperatorNormalisesSchroedingerOperator.lean b6b19b134b84e69b019601ec18496ad6429297c8、InertPlaceLatticeVacuumFixedAndUnique.lean cfd1e125a33453c5645ce990be0328f60d03267c、InertPlaceBothStabilisersFixVacuum.lean b2f754bbb19a5c4fdd7ea1ad2216f8b8a6c89786、InertPlaceIntegralUnitaryPointsFixVacuum.lean 548811d443357b6281408c499f5f33da1b1764da、LatticeStabiliserVacuumEigenvalueOneInertPlace.lean 42a27c0624eb2f956f275f4d4505d654c565c47a、InertPlaceLatticeStabiliserFixesVacuum.lean 6bf0cc21144fbaa3a26fe2515ea5bf6343d68672、ExistsComplementaryAdelicSchwartzRestFunction.lean f2c8c0d05a10be711d61c80131713334550527bb、DoubledVacuumEigenvalueEqOneInertPlace.lean 5c37152449f7a0f65b127fab2415e6ad5877039e、DoubledVacuumEigenInertPlaceLatticeStabiliser.lean 9976f92dc74256cdaa9e4ade0a754796d54a8365、LatticeStabilizerVacuumEigenvalueEqOneInertPlace.lean cdfaf00445347c615e04f4220be18d862966777e、InertPlaceLocalFieldDataExists.lean 891a7c204a2ec71b9482362e7509934c9e17b1b5、InertPlaceUnimodularHermitianFrameCoordinates.lean 071377cd554c50ba6070a43775489b296102bf03、InertPlaceLatticeStabiliserGeneratedDiagAntidiag.lean 3cfe3590d4184f3c5294f3fa6c935620ac854238、DiagonalStabilizerDoubledVacuumEigenvalueEqOne.lean 1f9143cc315a17d64eacab302a84d0c3555d631a、ExistsDiagOneNegOneConjAntidiagonalStabilizerMem.lean f630346ebb830656bc1e19cc46cdb2cc709b5f96、ExistsDiagonalStabiliserMulMemBigCellInert.lean 6cdb0916fc184a1a18f01a4cac38ff98e4d7ce12、DoubledVacuumStabilizerGaussDecompositionBigCell.lean 82a4d79cf1ef1cf8a6002ea7677b94cbd5b64b51。
- 静态质检：原8个编号章、358个文件内标签唯一、3个新增命题与3个证明环境配对、2处新增引用有定义，psmallmatrix 三处配对，新增正文8917字符。I 保持终端纸面归约；II/IV 实际估计与窗口开放；III 实际几何供给开放；V 两侧交换、Acts 运输、标准双曲群生成及双模型标量消去条件链收束。下一轮优先真实框架及双模型公式与第三板块几何，停止重复局部格论机制。第211章反例保留；整本 XeLaTeX、Lean 内核重放、全局公理、终端证明项可达性、精确经典文献编号及独立复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.251 — 评价非零平均、全群角色消去及 Siegel 极化运输（2026-11-25）

- 基线 908d9aae9569ee610eea82b51bddf013c6f5e062；正文提交 6fd28bc75d6bd36d42eec17882a15e65b909fc00，blob 9119d513b7ab9b943e71f1e1ee7c43cd7b92bb49。仅原位更新第548章及本台账；新增文件0、编号章0。
- prop:theta-evaluation-average-548：A 为 Lagrange，X:k^r→V 各向同性且与 A 交为0，A=A^⊥ 给辛配对到 (k^r)* 满射，选 Y:k^r→A 使 ω(Xx,Yy)=x·y。对任意 Schwartz φ，足够小的相空间格固定 φ；F_φ(x)=ℓ(T(Xx)φ) 局部常值，Weyl 交换式与 Y 方向固定给支撑在紧开湮灭格。非零平均不能从 F_φ(0)≠0 直接推出；取 F_φ₀ 在紧开 U 上为非零常数，对 B=U^⊥ 中 T(Yy)φ₀ 作归一化有限平均（由小稳定子有限商，不假设向量值积分），得 F_φ₁=1_U F_φ₀，L(φ₁)=vol(U)ℓ(φ₀)≠0。Haar 平移与 Weyl 交换给 X 及 A∩X^⊥ 不变；DT(Xx)=T(Xgx)D、ℓD=aℓ 给 L(Dφ)=|det g| a Lφ，精确正向 Haar 因子。对应 LinearActInt.exists_section/coeff_mem/exists_avg；代数泛函只需在 Schwartz 上积分，可代数延拓至全部函数空间，不假设连续。引用经典局部格湮灭双对偶和 Haar 变换，未补完全书精确文献编号。
- prop:theta-evaluation-character-548：二次局部域扩张 K/k，双 Hermitian A⊕(−A)，另一 skew 空间 B 具互补 Lagrange 框架 C_y,C_x，dim_K B=2ν。C_y 张量方向占辛空间一半，评价线唯一性与实际协变给 ℓΩ(g)=a(g)ℓ，非零值消去给标量角色（无需连续性）。取 X(z)=Darboux(C_x z D_A^t)，D_A 为双 Hermitian 的对角 Lagrange；各向同性且与 C_y 方向交零，前命题给非零平均 L，对 C_x zD_A^t 和 C_y zD_A^t 均不变，故完整 D_A 方向不变。pD_A=D_A t 时 z→zt^t，限制标量的行列式为 Norm(det t)^ν；Haar 变换与角色1的真实 SiegelRule 指数 dim_K B/2=ν 比较，消去非零 L 值及正模因子得 a(p)=1。双曲酉群相反抛物子群生成（可直接消费 v0.250 大胞腔图证明的域版本），故 a=1。对应 LinearAct.dbl_fix、LinearActAlg.lagY_iso/dim/exists_coord、SplitQuadraticAlgebraOrder.char_trivial。仅覆盖实际惰性处二次域扩张，不声称证明一般 IsQuad 的分裂二次代数版本。原模型：双评价 ℓ₂ 非零、有限盒函数张成，固定第二因子得非零 ℓ₂(-⊠φ₂)=bℓ；实际 diag(g,1) 盒相容性消去 b，得原模型全群评价不变。对应 LinearAct.weilB_fix。真实 locPairEx、locChar_one 须另供给角色1双模型，不从非分歧性推断全群角色1。
- prop:theta-siegel-polarization-548：源 u^t J conj(v) 约定，归一 C_y^t J conj(C_x)=I 的互补 skew 框架，双模型变换 γ(u,v;w,z)=(u,v−z;−z,w−u)，显式逆及双 skew 形式展开给酉性，γ(u,v;u,v)=(u,0;−v,0) 恰为 C_y⊕C_y。γ C₁=C₂s、pC₂=C₂t 给 (γ⁻¹pγ)C₁=C₁(s⁻¹ts)，以 ℓΩ(γ) 和 Ω(γ⁻¹)φ 应用旧规则，pres/adm 与协变保证适用，det 不变给同一变换因子。对应 SiegelTransportAlg.exists_gamma/rule_of_conj。原规则下降：Schwartz 代数张量积由有限盒分解及有限点评价单射识别，conjL(f)=conj(ℓ(conj f)) 线性；第二份调制坐标取负，conj(T(a,b)f)=T(a,−b)conj f，故 ℓ⊗conjL 在双方向不变。diag(p,I)、diag(t,I) 行列式不变；对 φ⊠conjφ₀ 应用新规则并消去非零 conj(ℓφ₀)，得 χ(det t)|Norm det t|^(n/2) 的实际原模型条件公式；零泛函单独处理，n 不因倍化重复乘2。对应 SiegelTransport.siegel_transport、SiegelTransportAn.boxL_inv、FunSieg.siegSt。实际 p、t、u=Norm det t 必须同一 Iwasawa 数据，不能另选。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读关键证明段，相对 src/Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting：LinearAct.lean 3363e3bfee3bbd2c3709bce7752107a412e2e59a、LinearActInt.lean fe4d573a31080dced6acc7a4d0884fdb91ae432e、LinearActAlg.lean a137829b0e4c6f8093b7ea25cf28c73056fac598、SiegelTransport.lean 1b2b195cad6db149387f39e04e77a256b8801342、SiegelTransportAlg.lean be358b2aab176f2d806c61965af06ff96dc63d13、SiegelTransportAn.lean 9db4ed75b6381f08c5b207e4f8618c429736fcd1；相对 src/Development/AutomorphicSpectrum/Proofs/MembershipProofs：LagrangianStabilizerCharacterTrivial.lean 0d6ce975eb93cde91001bf1dd2e16a5ee715a0b0（张量各向同性辅助）、DblCoordUnique.lean 8e52f767c952bb9422100117f502c20760cd3c9a、SplitQuadraticAlgebraOrder.lean b141c99a0ac020b60044eebf51b61a91ea74fac5；实际定理入口 SplitQuadraticAlgebraOrderStatement.lean 由检索核对声明和调用 char_trivial。
- 静态质检：原8个编号章、361个文件内标签唯一、3个新增命题与3个证明环境配对、1处新增交叉引用有定义、aligned 配对，新增正文7631字符。I 保持终端纸面归约，II/IV 实际估计与窗口开放，III 实际几何供给开放，V EvInvSt/SiegSt 的平均、角色消去、极化及盒传递机制收束。仍待实际 IsTriple.weil 的分裂、SiegelRule、盒相容、Darboux 坐标、locPairEx、locChar_one、ChartSt 的真实供给；不把条件推论当作全局无条件积分。下一轮优先真实上游供给和第三板块实际几何，不重复局部格论、平均及角色消去。第211章反例保留；整本 XeLaTeX、Lean 内核重放、终端公理与可达性及独立复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.252 — 原点图表共同零点、整框架与实际 Weil 表示来源（2026-11-25）

- 基线 2fefb2ffe5a978fb16b22dd6501e4513d48fc4da；正文提交 4024209be948e8b29d0c96a4cee4d9c5ab014d34，blob 7070af0aa0f06ec3fc6eb9d5daa2da3a0733ca4d。仅原位更新第548章与本台账，新增文件0、编号章0。
- prop:geoone-chart-local-548：B_I=rB(C,K',x,I)、D_J=R2(x,j2,J)、R=B_I∨D_J；基本图表倒置比值乘积，引用整闭包与局部化交换，给 B_I 及 D_J 的真实清分母方向，D 侧使用 Y_a/Y_j 而非 X_a/X_j。令 O=B_{i,ker e0}，嵌入 R_{ker e}；u∈O 且 u⁻¹∈R 则残值乘积1，u 已为 O 单位。先清分母得 B_I⊂O；Y0.cov 给 D_{j0}⊂O（j0 不必在 J），倒置各 Y_a/Y_j0，其逆在 R，得 D_J⊂O，故 R⊂O；残值非零者在 O 可逆，遂局部环相等且残值一致。对应 PLocEq.locEq_of、RYBasic、ValBasic；真实 IsFinCover 接口及 cov 仍待独立验收，不从有限性自动推导 cov，不使用 Y0.red 来替代。
- prop:geoone-origin-points-548：PtT 的坐标 X_a/X_i 全部残值0，若 i≠0 则取 a=i 矛盾；I 中其他指标的逆比值导致同样矛盾，I={0}，LocEq 得原点纤维 e0，J 不必为{0}。PtG：图方程取 (i,j) 得 ε(X_j/X_i) ε(Y_i/Y_j)=1；单位清分母得 D_{i}⊂R_{ker e}。ZF.gen 的生成元 b 具有 z_l=(x_i^N⊗x_i^N)(b⊗1−1⊗b)，归一化后方程为 (Y_i/Y_j)^N(ι(b)−j2(b))，消去单位得两残值相等，代数生成推广为 IsFix；Y1.off/orig 排除 i≠0 且给 X_a/X_0 残值0，逆元矛盾得 I={0}；IsFix 使 Y_a/Y_0 残值亦0，得 J={0}，Y1.fx 得 e0∈Fx。对应 ValuationMulBis.ptT_of、IntegralClosureMonoSubset.core/ptG_of，纠正此前未定位的状态；ptG_of 第四个 PtT 证明参数实际被丢弃，不以声明参数当作 proof-term 依赖。
- prop:geoone-fixed-jacobian-548：Y1.tan 在同一局部点给 G∈M_d(O)，ε(G)=A，r=(I−G)t，det(I−A)≠0 保证 det(I−G) 为单位，伴随矩阵给逆，故 (r)=(t)。对应 PFixLoc.fixLoc_key/fixLoc_of，提供实际 YKE 的坐标张成前件。第三板块本轮在 Y0/Y1/ZF 前提下收束 LocEq、PtT、PtG、FixLoc，仍须真实有限覆盖、cov、red、off、orig、fx、tan、det、ZF 构造及 YMain 迹公式拼接，不能把输入的 Y1 当作已证明。
- prop:theta-integral-lagr-frame-548：奇剩余特征、非分歧二次域及整可逆 skew Hermitian Gram J。半维各向同性 C 与整格交为饱和满秩直和因子，基 U；整对偶给 V 使 U*JV=I，H=V*JV 反 Hermitian，V'=V+UH/2 后 V'*JV'=H−H/2+H*/2=0。交叉 Gram 为 I，整体 Gram 为 [[0,I],[-I,0]]，行列式单位推出整基。实际 C_y 在此框架为 [T;0]，T 可逆但不要求整。对应 ExistsFrameLag.exists_frame_lag；初始格归一化仍需实际 exists_frame，不能从域上非退化推出整可逆。ChartSt：支撑群评价和幂等提升互逆，整群恰矩阵及逆整，稳定框架等价 C=0、A=TtT⁻¹，det A=det t，双陪集指数运输；对应 chart/phi_int/par/col。实际框架及辛形式仍待验收。
- 实际 Locpair.locPair_core、LocpairRep.exists_locOm/exists_form：支撑群与其他处 Weyl 作用交换，经 PfDictAd.acts_res 及 Rest 读回局部作用，Schwartz 上表示可经投影 P 延拓 T_g P+I−P，非自然唯一；局部秩一切片组装容许泛函，双模型规则借同一 Rest 消去，单处单位提升的全局模函数等于局部模函数。PfDictAd 及全局容许性证明尚未全部审计。
- 实际 IsTriple 来源：WeilTensorModels 五字段 base/geo/chars/weil/weil'；角色分别 (β,β/α)、(α,α/β)，α、β 在基域 ideles 上为 η^a'、η^a，商限制为 η^(a+a')。SquareThetaTripleHypothesesOfStanding.squareTriple_of_standing 与 ExistsThetaTripleOfSquareGridLatticeCompatible.squareTriple_tied 同时选择有限例外集、完全分裂辅助处、公共编号、格、两模型；tied 另有真实局部嵌入与格相容。逐处真空存在和几乎处处整格指示为真空可由优先选择指示函数组装标准族，不证明单处存在。ExistsAdelicWeilRepUnitaryPairSchroedingerModel 取 S.gram=−ξ₀JB⁻¹、T.gram=JAᵗ，故 ξ₀ S.gram⁻¹=−JB；第二群逆转置、第一群普通嵌入并交换因子。ExistsWeilRepHermitianPairRationalSchrodinger 经 thetaTr 的双射运输实际 ω，另调用 Schwartz、协变、容许、幺正、连续与两方向双模型规则。Published.WeilRepresentationUnitaryPair 仅 Prop 定义；ImportsBis 的实际定理调用 WeilExist.exists_isWeilDatumO、exists_isEtaTilde_unramified；ExistsWeilDatumOfSplittingCharacters 先构造标准 η̃ 幂分裂，再以 χ_Sη̃^(−dim S)、χ_Tη̃^(−dim T) 扭曲恢复目标角色。标准角色、基准分裂、扭曲保持全部字段及 thetaTr 双射等仍待公理及证明体审计；不得以文件名 Published 判断无假设。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。核读关键证明体，相对 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/LocalMaximality：ResidueOfTraceIsFiberSum.lean 783c04edc9e9503f52e4929c39f79baf67f0d384、PLocEq.lean 1a715580d23df383483615144b7ad3dbe5cdc44b、ValuationMulBis.lean b76ba091e111e1ebe04eeb89238d75bbede3cccf、IntegralClosureMonoSubset.lean 48574eeceb3e50ddd997e37eebd4bd9b79d305a6、PFixLoc.lean dba6bd4c2f2806a3c9386a7423b48d0001e99d81；相对 Foundations/EtaleClopenDescent：ExistsChartLiftOfFiniteCover.lean aa898cb3ce99a811c8b03688d252f5a23a259f1b。相对 src/Development/WeilBound：ThetaLifts/SphericalLattices/ExistsFrameLag.lean 72268bb3ec89f8f22e66dc25738d0f8bc100b380、CoreStatements/LocalThetaKernels/Locpair.lean 1fdedbe8942f99ffb7413b274f31fa37271a7408、LocpairRep.lean 12e1b26f4ff31d7eb3bca1408fa1c49893d39da9。相对 src/Development/AbelianVarietyTheory：BlockTheory/DivisorBase/WeilTensorModels.lean 4d0d94fd3fd9368e5428c05402979d6dd5123b4d、UnitaryConjugation.lean 85dc3dcd92684e92e7dc77cf8bd7220b848ec9ad；Proofs/DivisorProofs/SquareThetaTripleHypothesesOfStanding.lean 89b3ba097e6fc960da3b6695493b9fc2a6a92dcd、ExistsThetaTripleOfSquareGridLatticeCompatible.lean 7de76dde267a088713c179fb2b4398186c593614、ExistsWeilRepDualPairCharactersBetaQuotient.lean 168ad1c0fcd8c9ee075da256ee893e691f6b86f2、ExistsWeilRepSquarePairCharactersAlphaQuotient.lean 2752dccf82c3f061af0cdd35c0196c52d4a666c9、ExistsGoodSchrodingerModelConjugateDoubled.lean 7951d213af8783706b04c1d2f2dce7687d12282b、SquareModelNegSpaceGoodSchroedinger.lean fa1ced819bd01c581f56a39b4286095c3c222ee9、ExistsAdelicWeilRepUnitaryPairSchroedingerModel.lean 8edf717a87a7975271ac0cc12e9260f19de55c85、ExistsWeilRepHermitianPairRationalSchrodinger.lean a3419fc543e2c13b7148a41cd108d0409b0714bd、ExistsWeilDatumTransportAdelicSchwartzThetaTrans.lean 0865e8d5e960e8ccb14fcf1bc5ff45125b647b90、ExistsWeilDatumOfSplittingCharacters.lean bf40732fde1cf9be6557883cbf251533ecb7344b；Proofs/DecoratedLatticeProofs/ImportsBis.lean e9b56b43c40f6f2d32359b53a533df2162a4ce86；PublishedTheorems/AutomorphicForms₂/WeilRepresentationUnitaryPair.lean 8ccc22745e12dc1b30a08a0724ffaeb037116ad3。
- 静态质检：原8个编号章、365个文件内标签唯一、4个新增命题与4个证明环境配对、2处矩阵环境配对、正文新增7965字符。首次脚本因反引号转义失败，未产生提交；已修正并重新提交。I 保持终端纸面归约；II/IV 实际估计与窗口开放；III 原点局部条件链推进；V 整框架及实际表示存在性来源推进。下一轮优先实际 Y0/Y1、标准 Weil 分裂的上游真实义务，以及 II/IV 终端缺口，不重复已有格论与平均机制。第211章反例保留，全文 XeLaTeX、Lean 内核、终端证明项可达性、公理审计、精确文献编号与独立复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。

### v0.253 — 全实域拼接共同权、逐处选择与 VWin 文献接口（2026-11-25）

- 基线 34c15b12475855faa6e3aedc705971587eb584fb；仅原位更新第548章及本台账，新增文件0、编号章0。固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
- prop:svpatch-common-weight-548：非空整数多重集关于 t↦w−t 反射不变，按重数求和得 w|M|=2Σt，消去正基数得共同权唯一。对应 SVPatch 中 hHT/hwt 和 eq_of_multiset_symmetric_reflections；共同 HTF 来自 hodgeTate/hbc，不预设共同纯权。
- prop:svpatch-local-selection-548：全局 ρ 与 HTF 先固定；拼接给 cofinite 的 PropsB 比较，逐处无穷的 good 集减去有限坏集仍非空，选同一 Q 使 Dec 包含与 PropsB 同时成立，local_condition_at_place_of_decomposition_le_range 给 At，逐处选择不改变全局表示。对应 SVPatch 的 hgal/hpick/hD。good 的尖点分支使用实际非分歧位和惯性反证排除自扭；rowOf' 调用 litN.aut.gal，attRes_alt 与 galois_rep_patching_infinite_family、props_iso 及局部下降是必要真实供给，尚未独立证明这些输入。
- LitAut 四组记录 loc/aut/coh/cm；TopMainZj 18项局部、15项自守、11项CM字段，bc、gal 独立于 OpenImageCondition；dual 另有 smoothLift，per/gmp/st 独立入口。HVFinalU.pt_s 经归一化 Poitou–Tate，LemmaKOfLitN 使用 bOdd、pt_s、lfK、ltK；locPrints 七字段不得合并。TPCohC 先证正则代数性，再由 litN.aut.coh 取得某系数系统，经无穷小字符唯一性、algIso、cohTransport 回到指定系数系统。PublishedHypothesesFromPatching 的 galR 为全实域拼接，descU 为独立 DescWeak，仍需其余字段。WindowBoundOfLiteratureLevel 复用原 CountI/II/III/V→HVCore→VWin 401，未证明计数供给。
- 核读固定上游相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases：SVPatch.lean 902824ac9b896c09259b9c0bd26cc790014ac9c4，TPCohC.lean 7f9fd373e34917fa49051b81aa0202984519afe8，TopMainZj.lean 23b7a05606074da30e6f8eb3b3821e877a968d3e，LitAut.lean c9c972597441f9f26e9ada3f63d5c063cb6438bd，PublishedHypothesesFromPatching.lean 8a57b35c343ed717c225b04710c835f102deaa3b，HVFinalU.lean 03a1a89bfd216d404766ac95c0a6c6e11e307b0c，LemmaKOfLitN.lean d9b4b0270de55f739f2d097ffba669478feffcb9，KFinal.lean 9b26f8a76facea83b64788eaabdf30c492023644，WindowBoundOfLiteratureLevel.lean 01c499108485b16d33791a9e46fbb1e2af865522。
- 静态质检：367个文件内标签唯一，新增2命题与2证明环境配对，原有编号章不变。I 保持终端归约；II/V 不重复既有推论；III/IV 的共用拼接条件量词推进。尚待实际无穷选域、全局拼接存在性、局部下降、文献条件、统一估计与窗口。第211章反例保留；未验收全文编译、Lean内核、公理审计及独立复核；不提交未验证 PDF，不声明无条件 GRH。


### v0.254 — LemmaK 末端局部长度、群阶及统一常数（2026-11-25）

- 正文提交 [724bc3f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/724bc3f9d3af3d71e42989b00a9dd19c0866f888)，正文 blob 5ba972c70c5022f562f90ad52f743231a3a76019。仅原位修改第548章和现有台账；新增文件0、编号章0。
- prop:lemk-local-nu-548：有限指数 h 的 ℓ 进单位群子群含 (1+ℓ²)^h，经典 LTE 给 ν≤2+vℓ(h)+vℓ(e)，包含 ℓ=2；分解像指数整除惯性像指数且≤n，局部项≤2+floor(logℓ n)+e，素理想分解次数公式给 |S|≤n。实际 local_H0_length_eq_sum、ineOpen 与局部数据识别仍是前件。
- prop:lemk-length-548：扩展长度有限才取得组成列、各单模为 Fℓ，故群阶 ℓ^k 且 log|M|≤s logℓ+n(3+e)log(n+1)，不对无限群 Nat.card 的总定义值取对数；ℓ≤n+1 由 HasMuQ、primeLe，实际 VLen_le_shaLen_add、shaLen_eq_shaInv 仍需核验。
- prop:lemk-uniform-constant-548：设 x=2en≥2、Y=log(2D)>1/2、A=x^max(C,0)Y；局部误差≤4nY(2e)(2e+3)log(n+1)≤10x²Y≤(x⁹−1)A；exp B≥1+B 给吸收为 K_(max(C,0)+9)。统一常数先于域、素数、扭曲和局部数据，准确对应 NumFin.numFin。
- 核读 lemmaK_of_steps 的实际 h1–h21 组合：SThetaOf、SClassOf、SUpperOf→SFewOf→SNum→SFinal；BOdd 实际为 PositivityTheory.KB.bOdd_zk。SNum 常数 5(max(C0,9)+2)+11，STors 数值指数24，但真实挠同调界、SLayer、Selmer/Sha 计数以及 BOdd 尚未独立验收。HVCore 使用 hK、Ferrero–Washington、B=401、odd-free、CountZ；CountI/V 分别消费 ends0 两分量，CountII/III 使用 hK 和 sp4In0，不能用 LemmaK 代替四类计数。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties：ModularityArgument/ClassCounting/LemmaKOfLitN.lean 2b1e21f70e69ace53b5219e9e0807b6de0d1920e、LemmaKOfSteps.lean 6202fdeed68f7ca2c64e2f14ddfd416331bf1c10、SFinal.lean a960a48653fa69c34f72f5f8ed434135ff1163a6、SUpperOf.lean 8cccf88aa58f6e2bd69f080e46f4f10b4248d559、NumThree.lean 900c8e3fca10cdf9256061213dcc9453bf98f3d2、ExponentLe.lean 2b3e4233ad68b7007573c70feaf4703d85452b47、BOdd.lean 4a683e6c236327e51ab03bc84da83f6f1f0602cc；GeneratorCountTuples/NumFin.lean cdea1fa3945aef9d27013aa240a06c273901a28c；GaloisLibrary/GaloisCohomologyLength/CardAbove.lean cc76a575c437d03c951429cdc4e67b2373a1420a；ModularityArgument/ThresholdArguments/DenseThresholdCases/HVCore.lean f4b900eb48df14f16eea03d08b7d9ef077f3d4a1、DnEndsTop.lean 5e5955b5c1071f25eb2bd897d1af05a3c2ee8bed、DnEnds.lean d6ad50409b75fd0d1ecdad435452dc028e7bdd99、WindowBoundOfLiteratureLevel.lean 01c499108485b16d33791a9e46fbb1e2af865522。
- 静态质检：原8个编号章，370个文件内标签唯一，新增3命题与3证明环境配对，1组 aligned 配对，新增正文4635字符。第一板块终端归约保持；第四板块 ShaK→LemmaK 的数值末端推进；第二、三、五板块保留真实供给缺口。下轮只追 ShaK、SLayer、BOdd 与 SUpper 实际秩界，及终端确需的算术、几何输入；不重复局部长度乘法。第211章反例保留。整本 XeLaTeX、Lean 内核重放、完整公理与证明项可达性、专家复核未验收；不提交未经验证的 PDF/log，不声明无条件 GRH。


### v0.255 — ShaK 的秩计数、分圆扩域及指数运输（2026-11-25）

- 正文提交 [895af42](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/895af42e3f68d7661eb825f1cc9534ba60d519a2)，blob 2affb270154e384e2f7a042ac7a4b0bfb85f1927。仅原位更新第548章和本台账；新增文件0，编号章0。
- prop:sha-rank-fiber-548：对有限值集选有限生成的原像子群，结构定理给秩≤r，模 q 取系数及挠群余项给 q^r|H_tors|；按 β 的有限像分组，平移注入核像，得 b|T|。不把有限秩当作有限生成。
- prop:sha-supper-548：有限集合统一稳定阶 n≥2(k+1)+4；经典 Bockstein 在循环链层的核可整提升，Descend 消边界后诱导同调 φ；块对角及稳定性给 φ(z_t)=ℓ^t∏(1−ℓ^i)φ(x)，模 ℓ^ν 逆元对全部 x 同一；BOdd 秩界与 TorsStab 分别控制 k、k+1 两度挠子群。SUpper 条件式上界 q^r2 tc(L,N,k)tc(L,N,k+1)。真实 BOdd、KStability、KT.tors_le 仍待验收。
- BOdd 实际经 Bridge.bOdd_zk→FinalOdd.bStarOdd→sBStarOdd_of，核读周期分离与权 j=2,…,k+1 的乘子消去；rank_span_le 只消费 ker T⊆ker θ 及张量平坦性。实际 hSep、hSurj、hWt 及权分解是关键，不以经典稳定秩替代。
- prop:sha-layer-548：m=ceil(log_ℓ(4E+4))、d=ℓ^m，源 layerUniq 提供次数；由原始单位根、全虚数域及 different 导数包含/判别式塔公式得 d≤(n+1)(4E+4)、2E+1<ℓ^c,r2(L')、ℓ^c≤2n'、D'≤D^d(ℓ^c)^n'。同一 A 的 A^d−I 像包含于 A−I 像，余核满射给扩展长度单调。真实 exists_descends 共同算子识别依赖 genGal、layerGen、desc、shaDGen、cokerDual，不是任意扩域单调性。
- prop:sha-num-transport-548：先消 SFew/SCount 正因子，SSha 给 ℓ^s'≤T1T2ℓ^X，正性后取对数；num_poly 误差≤19u^4Y≤u^9Y；num_three 吸收得指数 max(C0,9)+2，num_down 用 u≤x^5、Y≤x^11Z 运输，精确总指数 5(max(C0,9)+2)+11。若真实 STors 指数24，则 C_Sha=141、C_K=150（仅条件链）。实际 SFew、SSha、STors、类数界、共同算子下降未独立验收。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties：ModularityArgument/ClassCounting/TorsionRankCounts/RankCount.lean 86433021ed2fcc3b36779bb539973123997b1021、RankCountAlt.lean 28a67533865647e2e00f1726ebec376f3e34136d、FibCount.lean ec22835beda82515f5689cb161abe44e3d023682、BockAbs.lean b52c8a47f9b451519312f6a854281bc807254a56、Descend.lean 610e78dda45d35c29283eb4dbe4bc26adc16eb5b、PhiZSeq.lean 22ea2e3d9bb48301249c9be41f6c8451ebb27eda、TorsStab.lean 75aec7ac2e31d217179077cc1febeb2f7c612d42；ModularityArgument/ClassCounting/NumThree.lean 900c8e3fca10cdf9256061213dcc9453bf98f3d2；LiteratureResults/KTheoryStability/ReductionBoundsTorsion/TorsionIntegers/Bridge.lean 7ff84d3d02c1f4cfb386505d590e2eb4e0c96f8c、FinalOdd.lean a2c342444c2bf90d11b59deb8f2d3d98aa47e6fa、OddSpanRank/SBStarOddOf.lean 565b92ed21384bb9eb1352d653a40cef0bd006cd、OddSpanRank/RankSpanLe.lean 664a1fb578bbfad5948f0fd6cb677532f4535b82；NumberFieldTowers/ExistsDescends.lean a59ab5ad148624635677ffa237c398a7d6088c12、LayeredIsomorphisms/Rootdeg.lean 2750da1a064db043df31e00fd7d0b3cbfde405c0；相对 src/Development/EtaleCohomology/CyclotomicDiscriminants：FinSLayer.lean 8175eaa395292dd9d9743bafd9be02ecaf6c374e、SLayerCut.lean e96c8477eda108f2a8ace8408738167d1090cd84。
- 静态质检：原8个编号章、374个文件内标签唯一、4组新增命题与证明环境配对、1组 gathered 配对、新增交叉引用存在，正文增加7393字符。I 保持终端归约；IV 推进 ShaK→LemmaK 条件链；II/III/V 仍保留真实供给缺口。下一轮优先 SFew/SSha、BOdd 的实际周期输入、同一算子下降及终端算术几何见证，不重复计数和指数代数。第211章反例保留。整本 XeLaTeX、Lean 内核、公理闭包、传递依赖及专家复核未验收，不提交未验证 PDF/log，不声明无条件 GRH。


### v0.256 — SFew/SCount/SSha 的共同有限层、检测及核估计（2026-11-25）

- 正文提交 [7e7a9c5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7e7a9c5a24f2c67d6e8e8daf04a9296e4a982195)，blob df21f2f907cc9c5a5ffbc2560a7dde61eda70b21。仅原位修改第548章及本台账，新增文件0、编号章0。
- prop:sha-pe-divisibility-548：二项式公式与 j=min(c,M) 排除 ℓ^(c+M) 整除不同幂之差，逐因子在模 ℓ^ν 环中取整除而非除非单位，得 pe | ℓ^[M(c+M)]。不误用 ℓ=2,c=1 的 LTE；空积、零环纳入。
- prop:sha-detect-kummer-548：F 含 μ_q，K=F(β^(1/q)) 有限 Galois，定性无条件 Chebotarev 每类有正密度素位，排除有限坏位及绝对剩余次数≥2（O_F(√X)）；剩余次数1给 O_L→剩余域满射，残值为 q 次幂使 Frobenius 固定根，单位根约化单射给原根固定，故 K=F。纸面直接应用经典定性定理，不使用 GRH 下有效误差。源 chebotarevDegreeOne' 的公理闭包仍待验收，外部文献精确版本及定理编号仍待核。
- prop:sha-few-injection-548：固定有限候选集后取 b=ℓ∏bα，全部合格素位 I 上分别固定同一评价族，组合到可能无限的乘积模；等值经 pe 整除给 norm 比值的 ℓ^[2e+2+(2e+3)(c+2e+3)] 次幂在每处为 q 次幂，SDetect 给全局幂，Few 分离前件给单射；消费 SUpper 得 q^r2 tc(L,4e+10,2e+3)tc(L,4e+10,2e+2)。实际 STheta、SPhi、SClass 评价及链构造仍开放。
- prop:sha-scount-kernel-548：Δ=g−a，N=Σa^jg^(n−j)，NΔ=ΔN=(1−a^n)g；a^n−1=qu 时 f:U/(ΔY+Ytors)→Y/(qY+Ytors) 由 sN 下降，核被 us 消去；有限 W 的 ℓ 主部核界 ≤ℓ^(th)，其中 us=mℓ^t、ℓ∤m、|W[ℓ]|≤ℓ^h；得到 ℓ^vℓ(|W|)≤|im f|ℓ^(th)。结合实际 cardW/cardEQ、EqHomLe、fewLe、selInj/selInvLe/selLCard，重构 SCount 精确指数 (b+vℓ(E))gens(L)+c+vℓ(E)；DatEx、Selmer 数据、真实秩界及群阶识别尚未验收。
- prop:sha-common-layer-548：每个无限层角色在充分大层可由 ℓ^ν 挠类群角色读回；有限集先固定再取共同 ν≥max(c,2,max N_z)，同层单射进 EqHom 得有限集≤B，反证 B+1 个元素给全体有限及长度 s、ℓ^s≤B。已定位真实 SSha：OrderOfOneAddPrimePowZmodPrimePow.lean 末尾 sSha=ShaAsm_holds LayEx_holds ClInj_holds；good_of 用 eqExt/up/pullEq 与有限类群统一消去指数，card_le 用 LayEx/ClInj/pullMem；ClInj 用 zmodToQZ、主理想关系、γ⁻¹ 提升与负扭曲等变及素理想类生成性；ShaAsm 用 resInfInj/resInfMem、procyc_of_top、shaLen_eq_shaInv。共同层有限性逻辑完成，真实延拓及限制单射仍开放。
- 固定上游 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；核读相对 src/Development/EtaleCohomology/CyclotomicDiscriminants：FinSFewOf.lean 4e084643259aca0182891bb055cc8ebd2f375b1a、SFewOfCut.lean 1c294cd3b56d004fc313c2e2febb40cf637e0b52、FinSDetect.lean a5f469fd24b2cacf8cc32ff797b04839a8391cd5、SDetectCut.lean 8a9947e16a8e61fd5fbb002d3b713e8163345c7a；相对 src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting：SelmerOrderCounts.lean d0b527a9966ce2c6e6a9bfaa7be6620abf548752、SelmerOrderCounts/PCount.lean c6a473b2ce1fc45ba140660a4f6808ae468aa388、KerFDelNm.lean 4567e543a6a8a20967eaf96d3c964489feb10ecd、EqHomLe.lean b91ada18f3e40f6d7eaee3443e50aa464797c898、RingEquivalences/OrderOfOneAddPrimePowZmodPrimePow.lean 1461d8636ef74a1ad316dd7a1b81102065d7ac69（核读末段实际 SSha 证明体）。
- 静态质检：原8个编号章、379个文件内标签唯一、5组命题与证明环境配对、1组 aligned 配对、2处新增引用均存在，新增正文7423字符。I 保持终端归约，IV 推进实际计数链；II/III/V 仍保留真实供给缺口。BOdd 周期分离本轮未新增证明。下一轮优先 SClass/STheta、Selmer 数据构造、eqExt/resInfInj 及 BOdd 实际周期来源。第211章反例保留；整本 XeLaTeX、Lean 内核、终端公理闭包、传递依赖及独立复核未验收，不提交未经验证 PDF/log，不声明无条件 GRH。


### v0.257 — 改用 76000 行精简版；五个主链板块重新定界（2026-11-26）

- 新基线：[lsernau/grh-lean@72fead1](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact)，Lean v4.35.0，Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679。旧上游 7cbf7a0 及 v0.256 以前的核读记录只作历史对照，不将旧声明调用直接当作新版依赖。可读版约30万行，部分证明不同，不混同版本。
- 主入口原位提交 [651a26e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/651a26e16f00a0d61a17156d1dcafb01eb7329a0)，blob a48ec8d23298156a74c6c018872a0a983201e077。保留旧主链输入文件及全稿入口，不新增文件、不新增编号章。主入口不再无区别输入旧主链材料；旧文件仍可对照。
- 精简版源证据（相对 grh-compact/src）：Statements.lean 1cd1bce93344065936b2b392b23306254e0785ef（与旧版相同）；Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997；New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65；New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a；New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05；New/Endgame/OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3；New/Data/DataExist.lean 634c6a1f88791a3bb770326785b70411e8289b41。
- I：五终端共用 New.grh；ε=(min(Reρ,1)−1/2)/51、β=1/2+8ε、M=18480q、a₀=M/2−1，核对单位类与极点排除，要求每个该类素数 d 的单侧界。经典函数方程归约可复用；entireL_ne_zero_of_primeError_le 的极点及二次扭曲选择仍需核读。
- II：Data.short_forms 的同一正有理数正规化同时供应范数与指数；核对 heightPerRow_le 的 Stirling 和水平窗口消去。局部 theta 除性、seesaw、尺度界仍待独立中文重构。
- III：Data.enough_forms 给少量平移与近满秩；从同一正规化像取基，Hadamard 及指数界得到 exists_family_covolumeSq_le。第二矩与 ramifiedColumns_fill_rows 实际供给未闭合。
- IV：Data.integral_forms_long 消费同一合格扭曲、体积非零及乘积公式；已重构 star_inequality：V=nh，利用 (d_r−n)(−h)≤4d_rx^99，避免假定 h≥0，消去共同 H₀。Selmer、交换恒等式及体积高度真实供给尚未独立验收。
- V：exists_data 与 remainder_eq；窗口取 t=10^6 log x，u∈[t,t²]，共同数据仅更新 logX₁；利用 B≥T/log b 得 R_M≤φ(M)x^(−1/2+6ε)+x^(−10^6)≤x^(−1/2+8ε)。不混用可读版的最终指数。Behrend、素数窗口、理想类选择、尺度保真、极点矩和余项识别仍须核验。
- 精简版 README 85d43d83a7fa3b496968ce9216f4a7d75e44e84a 报告内核和 Comparator 接受、公理三项；scripts/PrintAxioms.lean ec5adcfd7baeff36130db9a763720ba1a6567c57。仅为上游报告，非本轮独立重放。REFERENCES.md bc5207de20acf124d1f70c078a5157be639089b1 的196条仅57条核对过具体位置，Lib 归类不是文献充分性证书。只引用已匹配的经典定理。
- 静态检查：主入口9个标签唯一、4个 ref 均有目标；未独立执行新版 Lean、公理闭包及全依赖遍历。容器网络无法解析 raw.githubusercontent.com，现有 GitHub Actions push 工作流负责 XeLaTeX；编译产物未核验，不伪造 PDF/log。历史第211章反例保留，不宣布隔离。五板块为组织框架，条件链与真实供给严格区分，不声明中文证明无条件闭合。


### v0.258 — 精简版第二层必要供给（2026-11-26）

- 正文 [405a313](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/405a3132c3d2d348545db866d8cb3827331f557a)，blob a19bf54385fee5c1946e05613d64b7e87b5b77df；固定上游 72fead102f663d5c7a407964a13dc0cf9d977207。仅原位更新 closure-main.tex 及本台账，不新增文件或历史编号章。
- I：核对整化 L 函数、非主二次扭曲、正交性和 −1 常数，给精确变换 Φ=(G(s)/s−κ)/(s−1)，1 点可去及留数公式。给非负 Laplace 变换的收敛横坐标反证：实轴留数符号排除极点，再由 Taylor 展开与单调收敛延拓实际收敛。用固定 β、Y 的坏素数零密度、有限特征并集、部分求和与单位类素数倒数和发散选一个共同 d，消去扭曲零点，排除极点抵消。尚未独立核验 Gaussian theta 尾积分均值及三线界的实际供给；不能直接宣称零密度已验收。
- II：固定局部嵌入及 p，先选公共子模 S_p、指数 l_p，再遍历扭曲与好数据。β_p=ceil(g_p−e_p)，统一有理 q=∏p^(−β_p)；指数上界通过 IndexDvd.sup，而非逐列整性代替公共指数。定位四类局部除性，满标记的两子模和、水平 Fourier 算子、碰撞与普通整性；seesaw 的非零常数在所有扭曲之前固定，覆盖重数整除导子幂。实际标记移动、jet 除性、有限切割及指数定理待核。
- III：core:compact-few 独立证明精确少量平移常数5及缺口4η。缺口 g，增量 Δ≥c(g/(2d_r)−η)，势函数 5d_r log(1+g/(ηd_r)) 每步下降至少 c；维数整数严格下降。完整列空间经 ramifying 映射进入分歧列，不能将两维数互换。实际第二矩主项 1+9b^−4、坏投影及维数质量上界给 spread 误差 19b^−4/2，吸收后 b^−2；尖锐正型核和归一化仍开放。
- IV：同一扭曲族下单次高度求和 d_r(L−H₀)，平方及常数给 2d_r(2L−H₀)；补基用 j 与 j∘conj 两个整化矩阵，行列式损失 2e_p，不能假定嵌入与共轭交换。两高度相消得到 d_r(H₀−3L)≤V+2δ。压缩 Gram 算子用正交代表及矩阵行列式乘法解释；实际应用的非零性、比较形式、Hecke 值、Auerbach 局部界及 Selmer 供给仍开放。
- V：core:compact-window 以中心4半径 R>3 的 Cauchy 矩估计，k=ceil(t²/9) 及三项归一化误差均趋零证明共同第二尺度，固定 R 后统一全部 X∈[0,e^t]。有限正部素数和恒等式；模1常数与同模差值消去。Behrend 球面编码、无进位和严格凸性以及类群鸽巢选择完成。实际素数短窗口、元素阶与统一数据尺度待验收。
- 新核读上游文件及 blob（均相对 grh-compact/src）：New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2；Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9；Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean 1d873bd3fef2c4ba301ce38e0469cc1817e6aa11；New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547；New/Seesaw/SeesawTheorem.lean 0e6f5541f15ddb75c30751d22163bfdbd4194d91；New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316；New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6；New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518；New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88；New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1；New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14。复读 PrimeError 的调用者 OneSidedCriterion、ShortAndEnough、LongForms 和 DataExist。
- 静态检查：正文 9177→19241 字符，增加10064字符；12个标签唯一，5处 ref 有目标，21对环境正确嵌套。本机有 XeLaTeX/latexmk，但 git ls-remote 实测 DNS 无法解析 github.com，无法通过 Git 取得原件独立编译；不提交未经验证 PDF/log。Lean 未重放，不声明完整依赖图、公理闭包或无条件中文 GRH 证明。下一轮优先 zero_density_quadTwist 的均值与导子运输、正型核主项、标记 Hecke 移动及 Selmer 扭曲实际供给。


### v0.259 — 精简版第三层：解析板块纸面闭合与全局预算（2026-11-26）

- 固定精简版上游 72fead102f663d5c7a407964a13dc0cf9d977207，未见更新提交。主稿 [ecac6ba](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ecac6ba2d8ebecc9a6a4bb85b1c8b45be4c6de6e)，blob b44d12353f496c73559a7187d0aa254e14c8ed97。仅修改现有 closure-main.tex 和本台账，不新增文件、不新增历史编号章。
- I：完整纸面证明 Gaussian 均方、尾积分和、Poisson 反演、Mellin 恒等式、三线插值与紧致矩形 Gamma 下界、导子运输。辅助 Jacobi 权取 n 的奇部分，避免未经核对的偶分母约定；对 d≡7 mod 8 的素数以二次互反律与 (2/d)=1 保证与 Legendre 权一致。这是数学等效供给，而非声称内部符号逐点同一。均方按 kmn 为平方 (k=1,2) 与补集分类；平方项三重可和，非平方项 Pólya–Vinogradov 与 t^-2≤T²。尾积分和 O(T^(2+η))；零点迫使两尾积分和大于 T^(2η)，得到 O(X^(1−η/2)) 坏素数。连同 v0.258 的极点与 Landau 判据，I 纸面链在经典无条件引用下闭合，未独立专家复核或内核重放。
- II：标记 Hecke 算子保持整列模，单处指数预算 128 Aλ log b/(mp)+s/x^14+x^40，m次乘积求和为 128 log b/p·ΣAλ +m|Λ|(s/x^14+x^40)，乘以列维数。定位相邻 Frobenius 兼容及局部初等因子，实际 Columns.hasType_markOperator 与尺度吸收开放。精简版 allowedLoss 系数为3与4，不误用可读版系数2。
- III：第二矩的真实归一与帧固定逆包含归纳接口；主项 1+9b^-4、非 Bessel 补项 b^-4 c，质量上界的正式度及等维性。第二矩核、Petersson 矩阵系数仍开放；有限维势函数与共同基底已重构，不重复。
- IV：同一嵌入内对所有行、所有幂选同一 m 重扭曲，Mℓ=floor(r rowBudget ℓ)+1；balanced cocycle、pencil、Fitting 多项式与共同单位根是实际依赖。rowBudget= h₂^27(crudeUnit+vℓ X₀)+4f lossℓ，crudeUnit=vℓ C+2^-ℓ。唯一分解及 Σn2^-n=2 证明有限集预算 ≤h₂^27(log C+log X₀+2)+4fΣlossℓ logℓ，及 Hecke 比预算 ≤9(log C+2)。源 X₀ 非零来自 exists_length_shaOdd_le；实际 odd Sha、局部损失、Ribet 正规化、素数三角形及扭曲选择仍待验收。
- V：直接引用经典无条件 Siegel–Walfisz（Davenport 第三版§22；Kedlaya 讲义第10.11定理 https://kskedlaya.org/ant/chap-errorbounds2.html ，使用经典对数幂模数范围）。对于 q≤W^A、W≤U≤W^A，两端 e^U,e^(U+W) 的主项差 ≥e^(U+W)/(2(U+W)φ(q))，误差相对主项 O(W^(A+1−B))，取 B>A+2 得统一素数窗口。替代 exists_prime_modEq_one_log_mem 的长辅助证明，不假设 GRH，不宣称有效阈值。数据元素阶、理想生成元、全部尺度仍开放。
- 本轮实际核读/定位的精简版文件：Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean 1d873bd3fef2c4ba301ce38e0469cc1817e6aa11；Lib/Analytic/Primes/AuxiliaryPrimes.lean 37e94f73e3f575468ca888ac4ef4ee650a9e5444；Lib/Analytic/DirichletTheta/MellinTheta.lean 4183fcfb698ce3d76e5de2ead22ccbef36d58fc0；New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8；New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14；New/Selmer/TwistForRows.lean 802242498ad4530e7f52cc4f14e0a03be2c59f4d；New/Selmer/TwistTheorem.lean bdf0bed65edefd067b584695b1fac0b6acbbd754；New/Selmer/DenominatorBound.lean 5889d96fe1a6ad7926e0df09a7d183232f91c534；RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88 复核；另以搜索片段定位 RibetElement、AptTupleDefs、DeterminantBound、SizeEstimates、OddShaBound，不将片段计作完整核读。
- 静态检查：主稿19241→26718字符，增加7477；13个标签唯一，5处引用有目标，24对环境正确嵌套。容器实际执行 git ls-remote 仍报 github.com DNS 解析失败；XeLaTeX 和 latexmk 可用，但未取得本次完整原件进行独立编译；GitHub Actions 另查询。Lean 不在本地 PATH，未重放。保留所有未验收供给，不提交伪造编译产物或宣称完整GRH证明。


### v0.260 — 精简版第四层：共同算术数据与第二矩迹桥梁（2026-11-26）

- 上游仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿 [4832348](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/48323483f32f06760c512f0759d453b8c2c97e20)，blob 2a58a405d422733a417c46712c6f3d99f5e888f6。仅原位修改 closure-main.tex、本台账，不增文件或历史编号章。
- V：core:compact-data 完整纸面构造 Data 的全部字段。固定 P 与 ε，W=x^(ε/6)，logB=W^6、logX1=W；m、r 分别取严格大于 sqrt(x)、x^5 的最小2、3次幂，s=22log₂m≤32log x；五项 scale 最终同时成立。固定 n>max(7,99N₀d/(ε/6)) 给 Mω²≤W^n、2^s≤W^n。统一 Siegel–Walfisz 窗口供给所有 U；取 h_K+1 个互不相交窗口 10W^6+2iW，经分裂理想及类群鸽巢选不同 g₀,g₁ 与同一整数生成元 α，α barα=g₀g₁。K 与圆分域交为 Q（d 分歧判别），f=φ(N₀)C_s2^s、tops=C_s2^s。M=N₀C_s、q=M+1 的 2 进 LTE 给 ord≥2^s/(M+2)；选 H=2^k、H^n≤2^s/W<2^nH^n，H≤W；(M+2)(324s)^n≤W，球面编码适用，厚点数 >2^s/(2^n n W³)≥C_s2^s/W^6。厚点模 M 为−1、满足三项限制。长窗口更新仅改变 logX1，其余字段保持。V 算术数据及星号到素数余项的归约列纸面闭合（星号仍依赖 II–IV），独立复核未完成。
- III：core:compact-trace 给迹与平均秩桥梁：E₀=Σ|| (P*P−I)e_i ||，B=平均坏投影能量，A=平均 P_sP_s*。对 U_s=(RP_s)^−1F，维数≤E₀+B+sqrt(dim F·tr A²) 对某 s 成立。tr A²=平均 ||P*ρ(s)P||²_HS。若实际核提供 tr A²≤(1+9b^−4)c²/μ、E₀+B≤5cb^−4，即得精确 spread 常数19/2。前件不倒推；第二矩及第一矩和坏投影供给仍开放。
- II：实际列 Hecke 算子的自由水平陪集、parahoric 与逆转置边映射单射，整列函数模及非标记 Weyl 整可逆因子；列算子接入 hasType_twisted_hecke。逐条记录 HeckeSizes 的十项数值条件及局部参数，不混入全局水平。初等因子的实际近似投影、深度因式分解、整配对及两种计数仍待证明。
- IV：ribet_columns 真实量词：同一 DVR、检测三角形 h₂h/h₂²²h、标签、目标 Selmer 截断大于 floor(rBℓ)，迹分块后调用 ribet_first_order，输出目标系数 valℓ(C³d*)≤rBℓ。核对 odd Sha 的非零整数上界 2^(4(N+t+3)^27)h_E 及长度条件（非通用类数公式）。一阶 Fitting/trace ideal、crystalline 缺陷、odd Sha 和扭曲选择未闭合。
- I：复查奇部分 Jacobi 权、例外集、三线指数 −2η、固定模数和高度的量词。核验 Kedlaya 讲义第10.11定理 https://kskedlaya.org/ant/chap-errorbounds2.html ，保持无条件经典引用；解析纸面闭合不等同于 Lean 声明逐项内核重放。
- 实际核读或复读精简版（grh-compact/src）：New/Data/DataExist.lean 634c6a1f88791a3bb770326785b70411e8289b41；New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834；New/Data/Different.lean 44f64349db3642e89b752cc92979999edac5c185；New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48；New/Selmer/RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6；另核读 ElementaryDivisors.lean 的末端证明并搜索定位 Counting、RibetFirstOrder、QuadFieldSplitting 等声明，未将搜索片段算作完整验收。
- 静态检查：26718→34151 字符，增加7433；15个标签唯一，5处引用有目标，28对环境正确嵌套。实际 git ls-remote 本次仍报 github.com 无法解析，XeLaTeX 存在但未取得完整原件编译，Lean 不在 PATH；不提交未验证 PDF/log。不声明 II–IV 已闭合或 GRH 已完成。


### v0.261 — 精简版第五层：整模配对、正型 Fourier 界与 Ribet 首项（2026-11-26）

- 上游仍固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿依次提交 [9856a7a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9856a7af0e5668b6db352f0423196ca3ad498eef)、[8cc9b02](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8cc9b02f93bb3e5a3bf68a946b221d204c208024)，最终 blob b0e5804b0505e47e4d04c0d8e5df3cf01c6d1ba1。只修改原主稿和台账，不增文件。
- II：core:compact-pair 对实际非零参数给 of_pairing 的替代证明，RQ=I、βM≡aI mod aw，J=(I−QR)M 的 Smith 因子 t_i 非零且整除 aw 的计数 l 满足 e+l≤dim L。对剩余方向取 a⁻¹βQRMv_i，与基向量模极大理想一致；选取满秩子格，行列式与 a^e z^l 相伴。逐坐标消元把该预算传给任意有限族，保持 IndexDvd 实际定义，不以无限模基数代替。深度层数预算 Σh_i≤Σdim Vτ 的计数证明完成，深度权整除、Weyl 根引理、锥体积、近似投影仍开放。
- III：core:compact-fourier 完整重构 card_mul_sum_det_le。Fourier 正交基与标准基的张量 Gram，固定向量和控制两向量范数，Cauchy–Schwarz 得加权特征和 ≤q^(n/2)Y；加法特征正交性得 qΣ_singular Θ≤2ΣΘ+q^(m+n/2)Y。新增固定条件保正型（张量 Gram），中央正交幂等元 Σ|x(g)|²=x(1)。实际各阶 minor 求和、energy_fixingSet_le 和 phase 二次积分的数值界仍待验收。
- IV：core:compact-leading 及共同群环选择器：k 对全部字符为1、对每个行表示为0；q_e 的字符值 Cδ_ej，保留分母预算。分割 J_e 后模非整除 X_* 的单项式理想，首项系数为 ΠG_e(0)，无严格整除 X_* 的项。字符块、惯性块、公共 C 的估值核算给 b₀+Σb_e+t(Σv(o_v(1))+2|S|v(C))+(|J|+1)v(C)。ξ₀=1 保证 β_x=0。HasTriangleCost 到 Fitting 元素、Cramer 行构造和 trace ideal 实际关系未闭合。
- I、V 维持纸面闭合、独立复核待完成。II、III、IV 未整体闭合。
- 核读精简版：New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307；New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9；New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6；New/Selmer/RibetFirstOrder.lean a05cb18d1ee62520f104d41361099db4b23cbe1f；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；另搜索定位 New/Core/ModuleIndex.lean 的 IndexDvd 定义。
- 主稿34151→39597字符，增加5446；18个标签唯一、5处引用有目标、34对环境正确嵌套。本轮没有取得完整 XeLaTeX 或 Lean 独立执行结果，不推送未经验证的 PDF/log，不将结构质检表述为编译通过。


### v0.262 — 精简版第六层：深度计数、第二矩吸收、Fitting 对偶及双 Cramer（2026-11-26）

- 上游固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿 [e57cc8d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e57cc8d6799bda531f4c1b3b1c015d9d011aa08f)，blob ace9086b899ecae369d563fe82141306f685b996。只修改现有主稿及台账，不新增文件。
- II：core:compact-deep-count 在高成本非零单项式供给下，用系数限制单射、每字母指数平均 n/k、每变量深指标 N/2 得 Σdim Vτ≤D₀[1+Nn(2r/P+(k−2r)/P^(2r))/(2k)]≤(1+z)D₀。对应真实 sum_finrank_deepForms_le 的数值推论。DeepFormCost 的矩阵 A(y)²=0、I+A 的逆及高成本证明的实际 Frobenius 插值/消失输入已定位；尚待证明特化三角性和 exists_le_cost_of_vanishing。近似投影、锥体积、实际局部整性仍开放。
- III：core:compact-absorb 证明逆包含归纳的尾部吸收，S≤(1−u)K_A+uS，u=b^−4、K_A=(1+9u)mainEnergy·b^(−6k|A|)。反证 S>K_A 下新增处的固定向量和≤b^(−6k)S，保留严格更大集合，不循环。若 w≤(1+u)D_A、b^−12 C≤uD_A，(1+u)²w+b^−12C≤(1−u)(1+9u)D_A；差值4u−12u²−u³≥0。后两项为条件性吸收，实际尾项预算、minor 纤维计数、sieve/topKernel 与 packet/mass 的归一化未闭合。
- IV：core:compact-fitting 完整证明 exists_cost_le_relLength：p 杀掉的有限模由 O/p 对偶分离；若反例 v，取 w=ϖ^(a−1)v 令 ϖΦ(w)∈N 而 Φ(w)∉N；N'=N+RΦ(w)，多线性给 ϖF(N')⊆F(N)，formsMod 模 V 的像严格下降至少一长度，归纳至多 b_N 步。保留全部 Ψ 的量词，不假设 z_g 张成。
- IV：双 Cramer 纸面代数传递，对群环行向量 w 和分块矩阵 M，外伴随提升 W 给 c=wW、cM=Dw；A=D−Σc_i m_i，u(AV(w))=Σu(c_i r_i)。内伴随提升 H 给 βf=tr u(A V(w) H h)=Σtr u(c_i r_i H h)∈J，不除以 β 或交换非交换乘积。目标处 u(mh)=0 给 f(x)=D(x)tr u_x(h)。Amitsur 代数恒等式直接引用（源对应声明，未独立复核原文位置）。实际 HasTriangleCost 三角关系、行块 Cramer 预算、具体 Selmer/crystalline 缺陷仍开放。
- I：原 Landau 引理的渐近 O(e^v) 不必控制有限区间，原位补上局部有界性；实际素数余项局部有界，应用不变。若局部可积，可用有限区间非负截断的整函数修正。I、V 纸面闭合，独立复核仍待完成。II–IV 不能标为整体闭合。
- 核读精简版 New/TwistedHecke/DeepFormCost.lean f6c6a6f69b83d7b59e4b2de375e9407ca92f80d8；New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；Lib/General/Algebra/FittingDuality.lean 50c522f409cc0214163df1d26b77aede4aa8100a；New/Selmer/RibetCramer.lean 6f5a4b0d00c600aaa0acdbf118da2f7dffee1e69；并定位 CrudeEnergy、TopFloor、ClassMeans 等必要声明。
- 静态质检：39597→45997 字符，增加6400；21标签唯一，5处引用有目标，41对环境正确嵌套。本轮容器 git ls-remote 实测无法解析 github.com，xelatex 在 PATH，lean 不在 PATH。未取得完整编译输出，不提交未经验证 PDF/log；不将结构检查表述为编译通过。


### v0.263 — 精简版第七层：加权消失、尖锐尾部与逐块 Fitting（2026-11-26）

- 上游固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿 [d448a85](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d448a85c47471fca0e9af4946ba38feeecc10dcc)，blob da6ceb841ef8d9ec9c2302da0077677e2f28e462。仅修改现有主稿与台账。
- II：core:compact-vanishing 完整纸面证明 exists_le_cost_of_vanishing：设 h_i=x_i^κ_i−g_i，按正有理成本下降归纳，用 x^α h^γ（α_i<κ_i）保持成本地张成；mod J=交各点极大理想 d 次幂，|γ|<d 的向量数为 (Πκ_i)binom(|I|+d−1,|I|)。CRT 给商维数 |Z|binom(...)≥该数，故恰等且独立；低成本非零 f 不能在 J。任意特征适用。DeepFormCost 实际点数 P^[Nr(k−2r+1)] 等于深变量分母乘积；局部 Frobenius 特化、单射、低成本插值及高阶消失尚待实际证明，近似投影未闭合。
- III：按实际 fixingSet 选择一个 w∉A；外部维数 n=k+2ρ+1，minor 阶 m≤ρ+1。b^10≤q≤b^11，1000(2ρ+2)≤k，故 11(m+n/2)≤6k；新固定条件严格扩大 A，Fourier 界给每阶奇异权≤3S/q，全部≤3b^−9 S≤b^−4 S。此前未核验的 minor 纤维和数值现已给出并接入逆包含归纳。实际尾项选择 C=D_A=mainEnergy·b^−6ka，τ=b^(kf/4)，τ^44 besselEnergy≤mainEnergy，所以 τ^20 besselEnergy≤b^−6kf mainEnergy≤D_A，besselEnergy≤D_A；A 为全集时才遗漏 link，X≥q^f≥b^(10f)，τ^12 mainEnergy/X^k≤b^−7kf mainEnergy≤D_A。若相干主项 w≤(1+b^−4)D_A，则实际 CrudeEnergy 输出及数值吸收给 fixingSet 能量界。仍须证明 CrudeEnergy 实际判别式分类局部界、相干 link 的 sieve/topKernel、packet/mass 主项；不将条件性主项界视为已证明。
- IV：core:compact-block-fitting 证明 exists_rows_addVal_det_le：对 ψ(A)=M_d(O) 的行模 L 用 Smith 因子，模 p 共同零空间长 Σmin(a_i,v(p))≤b<v(p) 排除无穷及过大因子，Σa_i≤b；用矩阵单位左乘把实际 Smith 行基装成 N 中的块行，得到行列式预算。
- IV：exists_mem_fittingIdeal_block 逐 tie 构造：第一次长度扩张使 D_K 零于 L；按序加入 w_j=Φ(zφ+−zφ−)，早期 τ 差由原 tie 关系、早期 φ 相等与非 I 变量消失保证；HasTriangleCost 给 Cτ 差为零，DVR 对偶分离性推出 CX_j w_j∈K，行列式多线性得 C^|I|ΠX_j F(K₂)⊆F(K₁)。加全变量理想后 D_K₃ 零于 τ 且 φ 对相等，第二长度扩张给 c₂、C e_g∈K₄。取 X=0 后从 c₂C^d∈F(K₃) 提升 H∈F(K₂)，G=c₁C^|I|H，v(G(0))≤b+(|I|+d)v(C)。抽象 Fitting 层纸面闭合，实际 Galois cocycle 的 HasTriangleCost、Selmer 长度及全局组装仍开放。
- 核读精简版：Lib/General/Algebra/ZerosCostDegree.lean f572d0f6d5038d5e13b6de766797f44128a5990b；Lib/General/Algebra/BlockFittingBound.lean 9107737c82be74338b8843ab315bf11d1b186d51；Lib/General/Algebra/FittingDuality.lean 50c522f409cc0214163df1d26b77aede4aa8100a；New/Filling/CrudeEnergy.lean da67bf862a4c5e72ab6a81a7dfb462545cd8833f；New/Filling/CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；New/Filling/Setup.lean 的尺度字段及 ExtendColumns、GoodIdempotent 的维数声明。
- 主稿45997→53156字符，增加7159；23标签唯一、8处引用有目标、45对环境嵌套通过。容器本次实测 xelatex 在 PATH，lean 不在 PATH，git ls-remote github.com DNS 失败；不提交未经验证 PDF/log。I、V 保持纸面闭合待独立复核；II、III、IV 未整体闭合，未宣称 GRH 独立证明完成。


### v0.264 — 精简版第八层：Frobenius 插值、顶层 Bessel 核与 Tate 三角（2026-11-26）

- 上游固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [d069c37](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d069c37f165d121f0be1845bee3762d9d9eb7e21)、[cc18103](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cc18103175e51f69c6bf629e3ac8468fe75cca9b)，最终 blob 96fb414f4785ff40d4a541cc1e12a75b93592944。仅修改现有主稿和台账。
- II：core:compact-frob 完成 DeepFormCost 的实际非退化参数证明。循环 Frobenius 使 ι_s 像为有限域、核为极大理想，诱导剩余域单射。指标 t=(a,j)，ρ=a，σ=a+r 或 k−j，A²=0。取 h_t=0（j=0）或 J(i,a)∈{2a,2a+1} 使 i−h_t 偶。M=(c_{v_t,t'}^P^{h_t}) 特化 x_{b,s}→0^max(floor((i−s mod N)/2)−b,0)，j=0 偶时只同列、奇时同 a 的后列，j>0 时同 j 且 a'<a 为零，对角±1，故 M 可逆。低成本插值 g=Σw_t X_{v_t}^{P^{h_t}}，成本≤1/P；恢复 ι₀(y_t) 得点集单射，Frobenius 得 z_v^κ_v 的插值。g=1+A，g⁻¹=1−A，偶字母与奇字母 inverse-transpose 均把深变量送至 X_v−z_v(y)，非深变量不变；深度条件给各点极大理想 τ 次幂，接上 v0.263 加权消失及 v0.262 计数，深度高成本/总维数主链达到纸面证明。仅覆盖真实 HeckeSizes 的 r>0 情形。II 剩余 excess 锥、近似投影、局部除性及标记移动。
- III：按实际 Level.energy、Level.topKernel 定义，以同末坐标 t 保证共同积分域 B，R 半正定给逐坐标能量 E_R≥0 与 Q=∫_B E_R dσ。消费 measurePreserving_orbitPoint、stackMeasure_top 与可积性供给，inf over lifts 及非负 Tonelli 给 ∫δ energy≤Q。重构 lintegral_energy_le_topKernel 的正型与积分传递；测度接口未独立证明。精确登记 sum_blocks_le_topKernel 的 G_t、headDensity 正规化、共同水平群、单射及外整性，及 exists_finite_sieveSystem 的底层界。实际轨道包不重计数、Siegel 质量界、底层频率、packet/mass、CrudeEnergy 局部估计仍开放。
- IV：core:compact-odd 及 hasTriangleCost_tateTwist 纸面重构。共轭偶部 z+z^σ 在 tame/Frobenius 特征模 ℓ^ν 为1 时值为两 withConjInv 之差，IsPrimeTriangle.step 得 ℓ^h 杀差。crysCocycles.apply_eq_zero_of_cyclotomicGp 为实际局部消失输入，cocycle 共轭公式传递零值，故第一相对长度≤crystalline loss。全部 tame 值为零后消费 mem_selmerModule_of_tame_eq_zero。e=0 直接 shaOdd；e>0 奇部 T=z^σ−z，核中 u=2z，由 coboundary 前件 4d(a)z(g)=4d(g)z(a)，且 Z 中 coboundary 被 d(a) 杀，故 4d(a)^2 z=0，ℓ^h 整除条件给 ker T⊂S[ℓ^h]，商长≤shaOdd。无除以2。剩余 exists_isPrimeTriangle 的辅助处存在性、crystalline 估计、shaOdd 类群界及共同扭曲行 Selmer 长度。
- 核读精简版：New/TwistedHecke/DeepFormCost.lean f6c6a6f69b83d7b59e4b2de375e9407ca92f80d8；New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144；New/Filling/TopFloor.lean 9762970967aef90b3a4e025b7f2891d892c70111；New/Filling/FiniteSystem.lean 1c169e04852f767f1d1a0140448d902c16dd04e7；New/Selmer/TateTwistSteps.lean 941e383bd401d51e8a8c2d856320ef61c7fa17e7；New/Selmer/Corepresentable.lean 3e401695d96b8ea826d60dadf0174d366f85d37c；New/Selmer/RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18；New/Selmer/TiltingLemma.lean 62784266136a2936dd6f8d662b79fa051d28c470。定位 LevelGauge、TrianglePrimes 的实际声明。
- 主稿53156→62084字符，增加8928；25标签唯一、10处引用有目标、50对环境正确嵌套。本轮实际容器检查 /usr/bin/xelatex 存在，lean 不在 PATH，git ls-remote 无法解析 github.com；本轮未取得完整 XeLaTeX/Lean 输出，不提交未经验证 PDF/log。I、V 仍纸面闭合待独立复核；II–IV 尚未整体闭合，不宣称 GRH 已有独立证明。


### v0.265 — 精简版第九层：循环交错锥、整求值与统一长度预算（2026-11-26）

- 上游仍固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [bde5468](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/bde54686dddb2be9716257dbe25bacddafc35b7c)、[04eae50](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/04eae509ff85b69db2b9e94be274d2154199c56b)，最终 blob 00f0b918702deb8d0c13dc1891ebcd5a33e450d9。只修改既有主稿和台账。
- II：core:compact-cone 对循环置换族 Tπ，以最大范数证可逆，逐块消元给 |det Tπ|=q^k Δγ，Δγ=|det(I−q^−1 Aγ)|。排序后交错指示行列式为0或1，展开乘积并积分得 vol(Ω∩Σ)/volΣ=Δ₁/k!·Σγ sgnγ/Δγ（比例在正体积情形定义），与 N,D 无关，只依 q,k。单字母正号用上三角变换 F(β)_b=d_b(β_b−qβ_(b+1))，d_b=(q^(b+1)−1)/(q−1)，保坐标和且把交错锥双射至正正交锥，得全旗数精确抵消。明确零测墙及零体积情形。重构 InterlacingCone 两个体积定理。
- II：平移向量 u_b=2P^[2(r−1−b)] (b<r)，否则0；ν 偶 u/奇 Pu，σ=Tν 偶 (P²−1)u/奇0，坐标≤P^(3r)，消费真实 excessWeight_dotProduct_permStep 得边界 excess≤−1、其他≤0。平移 τ=(h+N(k+2))σ 入零锥，单字母 slab 截面体积界，GL 全旗公式。最终 excess 维数常数尚需精确数值吸收及 finrank_excessCond_le_volume 的 Frobenius 放大、最小权与 root_lemma，未整体闭合。
- II：core:compact-eval 证明有限剩余域 Q 上齐次次数≤Q 的全网格消失判据（等号处 X_i^Q 降为不同 X_i，不与其他齐次项冲突），用 d 的单位值、反证 f·d 消失、求值基行列式为单位，得到 ClassMean.eq_top_of_eval_monomial。core:compact-diag 用 Legendre floor 赋值和传送次数矩阵证明整 q_α=p^(sf)/multinomial(α) 及转置配对，超截断次数取零。N 个字母的补偿 p^((k+k²)o₀N²) 与源一致。按泛转置块矩阵张量系数及选权基的 Levi 轨道模 U，以整自由模上的迹构造 class mean：共轭相容、异行列权平方零、满足 P 时像落 U 且迹等于 p^(k²f) eval_1、基向量轨道展开给低支撑共轭泛函张成。对应 ClassMean.exists_mean，待独立复核。实际 exists_projector 的 Frobenius 系数整除与两种均值的张量消去仍开放。
- IV：检测点联合单射与逐点 annihilator 给 length Z≤v(Πa_i)，e=0 由全局类域论得 length shaOdd≤v(h_E)。按源 X₀=h_E Π_(0<e<t)(16φ(N)X_e²)^(y^20)，y=N+t+3，若 X_e≤2^((N+e+3)^6)，则 log₂ Y_e≤4y^6、项数≤y，X₀≤2^(4y^27)h_E。正扭曲的共同整数预算数值完成，实际 Stickelberger/Kolyvagin annihilator、有限检测点和 4φ(N) 字符分量传递仍未证明。不是直接引用 Iwasawa 主猜想代替源有限层定理。
- III：本轮主要时间投入 II、IV；没有新完成相干主项证明，保留 v0.264 的 Bessel 核及未闭合测度归一化，不虚报推进。
- 核读精简版 New/TwistedHecke/InterlacingCone.lean 23d3fd2c39ef5ee3c3ce7e908436b86cff7e2676；New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9；New/TwistedHecke/ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf；New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307；Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195；定位 FittingDuality.length_le_of_detecting_points、StickelbergerInteger.exists_isStickelbergerBound。
- 主稿62084→70767字符，增加8683；28标签唯一、11处引用有目标、57对环境正确嵌套。本轮实际命令验证 xelatex=/usr/bin/xelatex，lean 未在 PATH，git ls-remote GitHub DNS 失败（128）。未取得完整编译 PDF/log，不能推送未验证产物。I、V 纸面闭合待独立复核，II–IV 未整体闭合。不宣称独立中文 GRH 证明已完成。


### v0.266 — 精简版第十层：Frobenius 整除、Bessel 归一化与 Stickelberger 整数（2026-11-26）

- 上游固定 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [94154ea](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/94154ea8698d563ef49c17b1149bbddc7f3fc563)、[ac6bccf](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ac6bccfd0f8dc68c7ededa5ec1802a4b8598960a)，最终 blob 3a62f48293989cfb2bcf203b4607a0acc85d7bad。仅修改既有主稿和台账。
- II：core:compact-frob-filter 完成 frobOperator_mem 的乘法过滤：矩阵连乘中间权抵消，偶字母按行选择 m，奇字母在同一个 m 的转置伴随矩阵余子式内用其余各行，零行权和给负号；对称幂及 Kronecker 积累加损失 Nnk(ℓ+2)u。实际 A(m,b)=ηP^m J_b/(2q)，u=1/(2P^ℓ)，j=i 权 A(N,b)，其余字母权为行列差；α(s,d)=A(d+循环代表(s−d−i),b)。逐项 Frobenius 只模 p 时为同态，故共轭差被 p=w² 整除，Gauss 指数≥2−2uP^d≥1，足以满足过滤条件。深指标代入给 x=ηE_(i+ℓ)/2，非检测字母平衡权消失，系数指数≥η(E·β−rowWt)/2−1/2，偏差>2c+1 推出 w^c 整除。平凡过滤给每字母次数≤Nnk(ℓ+2)P^ℓ。对应 FrobeniusFactors 三个实际声明；剩余 exists_projector 的均值张量消去、Levi 共轭组装及 excess 的跨旗 root_lemma，未整体闭合。
- III：核对 Moments 中 k 的后继模式匹配，r₀=c_G^(f/2)F_*/(I L_*)，其中 F_*=frameScaleProd，L_*=∏_{v,j}frameScaleSq。sieve 因子 V^n/(L_*² deg)，packetConst≤(1+b^−9)D deg c_G^f/V^n·(νF_*/I)²，故 r₀²ν² 归一化精确抵消。令 y=b^−6ka，a≤f，得到 Ccut/ν²≤(1+b^−6)(1+b^−9)D[(1+b^−10)^f(1+b^−6)y+b^−6kf−10]≤(1+b^−4)Dy；使用 f≤b/1000 和 t=b^−6，(1+t)^5≤1+6t≤1+b^−4。有限 Weyl 截断、共同有限处 T 及有限 t 的小邻域交，再连续极限与非负有限子和上确界，接 v0.263 尾项得到 fixingSet 目标常数。实际 exists_hasSum_cosetAmplitude、sum_blocks_le_topKernel、exists_finite_sieveSystem、sieve、admissibility 与无限/有限处 bandLimit、headDensity 一致性仍为前件，未宣布主项整体闭合。
- IV：显式构造 IsStickelbergerBound。整 Bernoulli 多项式 P=(e+3)!N^(e+2)B_(e+2)(X/N)，D=(e+3)!(e+2)N，b=P'，P(X+N)−P(X)=DX^(e+1)。有限群卷积矩阵 T_{s,t}=g(t/s)，g=2b+(-1)^e δ_1+δ_{−1}，复字符特征值在同奇偶时为2(-1)^e，反奇偶时为−2D(e+1)L(−e,χ)≠0（经典函数方程和 Re>1 Euler 乘积，非本原 Euler 因子亦非零）。取 X_e=|det T|a(N+1)a(2N+1)，a(c)=(c^e−1)(c^(e+1)−1)；两 c 互素、模 N 为1。任意特征零整环反奇偶字符经伴随矩阵得 X_e=2uB，B=Σχ(t)b(t)。f₀=Nm，二项式展开给扭曲 Voronoi 同余 (c^(e+1)−1)S≡(e+1)c^e f₀ A mod f₀²；整多项式望远镜给 DS≡f₀B mod f₀²，消去非零 f₀ 后乘2u，w=uD(e+1)c^e 与 m 无关。Bernoulli Fourier 界及行列式展开给 |det T|≤d!(10M)^d，y=N+e+3≥5，M≤y^(3y+2)，log₂ X_e≤3y³+7y²+10y+2≤y^6。完成统一整数构造与扭曲同余纸面推导；经典公式的精确文献定位和实际 Kolyvagin 层、正扭曲分量 annihilator、检测点及字符分量传递仍需完成，不等于 shaOdd 长度定理整体闭合。
- 核读精简版 New/TwistedHecke/FrobeniusFactors.lean c6cb25c36279a298cf4de03a6b788786354e00f3；New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444；New/Filling/GlobalSieve.lean 0ad01a3eec4c5dcd2a51bb1d9773f7834970e372；New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727；Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean 8745d5ed91856758a39027c95fbc0b97087005be；定位 BesselSystem、RootLemma、TopFloor 相应定义。
- 主稿70767→79825字符，增加9058；29标签唯一、12处引用有目标、60对环境正确嵌套。实际容器检查 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote GitHub DNS 失败。没有取得完整编译产物，不推送未经验证 PDF/log。I、V 纸面闭合待独立复核，II–IV 尚未整体闭合，不宣称 GRH 独立中文证明完成。


### v0.267 — 精简版第十一层：近似投影张量组装、正核递推与单位和整除（2026-11-26）

- 上游最新核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [9e3fa52](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9e3fa52bf00378b63810deada7e3c1a506e44d14)、[9d4d374](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9d4d374257c95aec05d1b9ad8693060b635d1ccc)，最终 blob 71f78821e80692de9f169fd2f37d7ab17a9f04d7。仅修改既有主稿和台账。
- II：core:compact-projector 对应 exists_projector 及 exists_tensor_dual。f₀=o₀N，D₀=Nnk(ℓ+2)P^ℓ，源严格尺度给 D₀+k<P^N=p^f₀。张量泛函逐字母取值再乘积，有限系数和定义。t₀=θ−(2c+1)，κ⁺ 全权均值、κ⁻ 高行权均值；差只支持平衡且 R≤t₀，B/B' 对角配对给 BB'=p^(kf₀N)I。Levi 共轭保持深度行块与行选择长度，伴随转置共轭亦相容。图像的高 excess 行与低行权差>2c+1，由 v0.266 整除。配对展开的全正项给 p^(k²f₀N)I，其余含 κ⁻ 的项固定一个字母、使用高行权泛函 Levi 共轭张成，其他字母均值不变，转置配对把左向量换为 ρ((u⁻¹)^T)y；高 excess 行已整除，低 excess 行与高行权差>2c+1，故混合项全整除。目标标量 p^((k+k²)o₀N²)，三项结论纸面推导接上 v0.265、266，待独立复核整均值构造及指标方向。跨旗 root_lemma 的 Stepanov 计数（首一互素因子乘积）及 Gauss 代换误差（单项式乘积差望远镜）两个通用接口已重构；实际两代换余量、目标系数及 excess 维数界、标记、全局装配仍开放。
- III：EichlerFlag 的 SieveSystem.pi、step_sum、nonneg_and_lowerSemicontinuous：核乘积用 Fubini 与 Schur 正性，有限头和频率界用三角不等式，逐层积分与 Fatou 传递非负及下半连续。core:compact-sieve 给 one_sided_poisson 的条件性递推，c_i=vol(Ô)/Π_v L_(v,i)^2 为 Jacobian 与有限处限制推送因子；零频率积分主项、非零频率 hP 界、非法频率平移消去，按头末坐标拆对角 S_(i−1)(A) 与非对角 ΓεΠ_(j<i)c_j，得到 c_i(S_(i−1)+2ΓεΠc)，基例 c₀(E_n+Γε)，归纳得 (2i+1)Γε。实际自对偶与测度支撑、单边 Poisson 格点不等式、sum_frequencies_le、头权预算、局部核供给尚未独立证明。接入 v0.266 主项归一化，未宣告板块 III 闭合。
- IV：sum_floorDiff_dvd：M_j=Nℓ^j，A_j=U_j+ℓ^eψ(ℓ)A_(j−1)。同一个 w 给 C=(a^(e+1)−1)X≡2wA_j mod ℓ^j；e≥1 使低层同余乘 ℓ^e 后可提升；(1−ℓ^eψ(ℓ))C=2wU_j，左因子为单位。反奇偶 ψ 保证 x↦−x 的加权求和换元给 F_j=2U_j，无除以2，故 F_j|C。j=0 零环平凡。明确后续 nsmul_component_eq_zero 所需实际 cycloGalGroup 非零限制、Chebotarev、Jacobi 族、artin_law_component，及大素数 detecting_points 的 Kolyvagin 下降。未证明 4X² 消去和实际检测点存在，IV 尚开放。
- 核读上游 New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307；New/TwistedHecke/RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7；New/Filling/GlobalSieve.lean 0ad01a3eec4c5dcd2a51bb1d9773f7834970e372；New/Filling/EichlerFlag.lean 3da2606a049a092719b779802cb8ead3af7141ce；Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b；定位 Lib/Adelic/Adeles/OneSidedPoisson.lean 的 IsDualFamily.sum_le_of_fourier。
- 主稿79825→88946字符，增加9121；31标签唯一、12处引用有目标、64对环境正确嵌套。实际容器检查 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote GitHub DNS 失败；主稿提交 9d4d374 的 combined status 为空且连接器的 PR 工作流查询为空（不能据此断定所有 push 工作流均未运行）。未取得完整 XeLaTeX/Lean 编译输出，不提交未经验证 PDF/log。I、V 保持纸面闭合待独立复核，II–IV 尚未整体闭合，未宣称 GRH 的独立中文证明完成。


### v0.268 — 精简版第十二层：跨旗根引理、Frobenius 放大、单边 Poisson 与奇字符消去（2026-11-26）

- 上游最新核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [1c0f609](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1c0f609dbabeb8536cd3fdb070a57a96ba04130e)、[9bc58b5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9bc58b5920a8de93118bd1ab296a1f686fcd8a94)、[57368d6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/57368d6ceb1ede57c7bd1b40e9449794bed202b3)，最终 blob c788092906786bc95a76c2169ced2fdeb7ded6f0。只修改既有主稿及台账。
- II：root_lemma 的双过滤，记 x_s,y_s 为对根变量，h_s=P^((s−i) mod N)，m(x_s)=qh_s，e(y_i)=q、e(y_s)=h_s(s≠i)，ω=(c(y_i)−c(x_i))/q。χ 合并 y_i 到 x_i 并乘 T^m，η 非检测字母交换变量乘相应 T^e 和奇偶号，Ψ 是变量映射 χ−η 的代换。G(−ω,m) 权保留、η 余量≥2/25 或2/5，均大于1/20。取模 w^(l+1) 的 X^(πα) 系数 Φ(T)，次数≤m·α，顶系数 f_α 非零，因为合并指数及 m 权唯一恢复 α。对 Levi 交换根变换后 Taylor，模 p 的 Frobenius 主项与 w² 误差逐类验证 G(ω,e) 保留；将复合代换应用 g(r)^−1 f 得 Φ(T+ι_i(r)) 的阶≥e·α。Stepanov 计数得 q e·α≤m·α，即 E_i·α≤0。未假定商环为域；仍需独立复核 polyAction 指标方向。
- II：Frobenius 放大 M=q^t，取 M^(kN) 个 V 副本，γ(u)≡u mod M，字母次数在[kM,(k+1)M)。A(F)=Σ X^γ(u)F_u(X^M) 线性单射；剩余域系数 q 次幂不变故代换与放大交换。Levi/Iwahori 代表的最小权非零项经 I 不降权与 root lemma 得非分界 excess≤0，分界由 α=Mβ+ε 得 excess≤h+N(k+1)，α/M 在 slab。网格系数映射单射，Jordan 可测极限给维数≤[L:I]vol。使用 τ=(h+N(k+1))σ（选取比源稍小的合法平移）入零锥，HeckeSizes 给 D_s≤n+n/h；全旗数精确抵消，[GL:parahoric]dim≤binom(n+k−1,k−1)^N exp(Nk/h)≤(1+κ)binom(...)^N。消费真实 parahoric 不降权与指数接口；深度、excess、投影及配对已有连通纸面推导，实际 Hecke 矩阵组装、标记移动及局部全局指数仍待核验，不宣布 II 整体闭合。
- III：core:compact-poisson 重构 IsDualFamily.sum_le_of_fourier。对有限格点和的任意严格下界 s，用下半连续取小邻域，选商群非负连续截断 φ，J=∫φ>0。H(z)=∫_A F(x)φ(z+x mod E)dx 连续，商积分公式与 Tonelli 给 H(0)≥sJ；Fubini 得 Fourier 系数 φ̂(ξ)F̂(−ξ)，绝对和≤JS，字符 Stone–Weierstrass 唯一性给 H(0)≤JS，故格点和≤S。明确消费经典 adelic 自对偶、商 Haar 质量1 与积分公式；Tate 论文具体位置待复核。接续 v0.267 筛法，实际频率支撑/有限处限制测度、频率和预算、头权和及局部 Bessel 核构造仍开放。
- IV：修正上一轮限制非零前件：component 中 z(c)=0、χ(c)=−1；Sah 恒等式来自交换子零值，若 cycloGalGroup 上全零，则2z=0。4X²z≠0 时 z'=2X²z 在 K 的绝对 Galois 群限制非零。有限半直积商与经典 Chebotarev 选 q≡1 mod Nℓ^ν 且 z'(φ)≠0；同时避开两个零子群可用群非两真子群之并。选择 (a^e−1)(a^(e+1)−1)|X；消费 exists_jacobi_family 的等变、q 外单位、floorDiff 赋值及 artin_law_component 的局部假设，得 Fν·2(a^e−1)z(φ)=0。v0.267 的 Fν|(a^(e+1)−1)X 和该乘积|X 给 2X²z(φ)=0 矛盾，因而条件性 4X²z=0。Jacobi 族及 Artin 局部验证仍未独立重构，大素数检测点 Kolyvagin 下降开放，不能以 annihilator 代替长度/生成元界。
- 核读上游 New/TwistedHecke/RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7；New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9；Lib/Adelic/Adeles/OneSidedPoisson.lean a25be173895ff618778b3be176cb191f489f5ad2；Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b；Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf；定位 TwistingData.excessWeight、DecompositionLocal.sah。
- 主稿88946→99235字符，增加10289；主稿9bc58b5静态检查32标签唯一、13处引用有目标、66对环境正确嵌套；57368d6仅校正局部前件措辞，不改变环境或交叉引用。实际容器检查 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote GitHub DNS 失败；9bc58b5 combined status 与连接器的工作流查询为空，未取得完整编译输出，未推送未经验证 PDF/log。I、V 纸面闭合待独立复核，II–IV 未整体闭合；不宣称 GRH 独立中文证明完成。


### v0.269 — 精简版第十三层：Hecke 双侧分解、标记及频率权（2026-11-26）

- 上游最新核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [5cbf845](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5cbf845ccbad47cd2dff3a8e9a82a6360eaab169)、[7c1724a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7c1724a7b91c30611b2fcf5788ebe0e1686f966a)，最终 blob fbe8bbb345d286578e036cb3d9be0ec3f03ba9ba。仅修改既有主稿和台账。
- II：exists_depth_factorization 的原始因子 excess 条件：parahoric 深度对角共轭整性把 JF 的整除传到所有框架；Smith 因子均整除 w^x，故 JF=w^xQu 可解。权 ω=depth−E_i/2，对各指标取所有框架共同 w 阶并截断于 max(0,ceil(x−ω))，若最小总权<x，实际系数达最小且根引理适用；E_i≤0 及 JF 整除给最小总权≥x 矛盾。高 excess>h≥2c 的系数于是整除 w^(x+c)，消去 w^x 得 Q 的 excess 条件。Levi 保持深度行块。明确使用 parahoric 整性及前轮 root lemma，待独立复核。
- II：hasType_twisted_hecke 真实双侧组装：J_s=D_wρ(g_e^T)，J_t=D_wρ(b^−1)，边与类指标按源映射；A B=J_t^T(U⊗B)J_s，B 不可假设为单位。J_s=Q_s d_s，J_t=Q_t d_t，R_s Q_s=R_t Q_t=1；K=(k+k²)o₀N²，c=2K+2，a₀=p^K=w^(c−2)，M=(U^−1⊗Z)R_t^T，C=Q_t^T(U⊗B)，由 y≥6c+2 给 CM≡a₀I mod w^c。Q_s u−Mv=w^(c−1)F 推出 F 的高 excess 剩余系数为零；of_pairing 给 d+l≤|X||H|[GL:parahoric]dim excess≤(1+κ)d。两侧 det 因子各 w^(|X||H|U')，中间补偿 p^(Kd+ml)，合并 w²=p 得指数 |X||H|U'+Kd+ml≤(z+y+κm)d，U'≤(1+z)D₀，K+1≤y。扩大 AB 的像到 A 的像，再沿 f 映射到实际列空间。局部算子纸面组装完成，需独立复核旧 of_pairing、转置及陪集方向。
- II：标记接口：d_l=diag(p I_r,I) 的共轭整性给 parahoric；自由类代表、Weyl gauge、单行 Schur、辅助因子整可逆及标记标量抵消给实际算子公式，边单射依类自同构平凡和局部陪集判据。仍消费 exists_reps_integralAbove、exists_eq_map_mul_rep_mul、heckeFun_eq_sum_pullback 的实际 adelic 前件。HasType.prod 复合预算为 m Σ_l(z_l+κ_l j_p+y_l)dim；源纤维计数、jetCeil 与尺度吸收至 3 loss(p)dim 仍待展开。全局允许损失：C=faL²,L=log b,W=log x₁，短素数 mc±1、非短素数 p=c 分到3个槽，m_p/p≤2/c；N 例外分到第四槽并消费 4mfb log N≤6CW。调和和给 Σerr log p≤24CW(1+W)≤CL（W≥4,W⁶≤L）。明确 N 特例尺度待核验。
- III：sum_frequencies_le 的点态支配：乘积公式 sqrt(genIndex_T(y))≤Π R_v，R_v=|Φ_v y|；A_v=|c_v|⁻¹≤|x_v|≤B，min(1,B/R_v)^6≤(2B²/(1+R_v²))³；分母 d≥1。直线 y↦E(1,y) 单射，消费 Gram 格子接口 Δ(L_y)≤d_T(y)Π(1+R_v²)；点态权≤Δ(L_y)^−3 Π|x_v|^k(bB²)^3。NearTerms 的直线计数≤(400f rd_E)^(3f)，400f≤b 得真实频率和界。Gram 判别式与分母逐处等价、Siegel 引理与直线倒数和、头权 Γ、局部 Bessel 核仍开放。IV 本轮无新增深层证明，不虚报进度。
- 核读上游 New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307；New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9；New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48；New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547；New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a；New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473；New/Filling/GlobalSieve.lean 0ad01a3eec4c5dcd2a51bb1d9773f7834970e372；New/Filling/NearTerms.lean bd8a969f8d1bda48ca0468c28a8a62bc78e280ce；定位 GramLiouville、FinitePlaceDensity、LatticeComplement、LiveSum 相应声明。
- 主稿99235→108237字符，增加9002；32标签唯一、13处引用有目标、66对环境正确嵌套。实际容器 command -v xelatex 返回 /usr/bin/xelatex，lean 不在 PATH，git ls-remote 无法解析 github.com，未取得完整编译产物。I、V 保持纸面闭合待独立复核，II–IV 尚未整体闭合，不宣称 GRH 独立中文证明完成。


### v0.270 — 精简版第十四层：标记预算、碰撞消去、theta 整性及直线格点和（2026-11-26）

- 上游最新核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [9aece50](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9aece500c1deeeebda033ab23ed7ed805faafe05)、[8f64e65](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8f64e6584972df4a67f474a1e27ac676c6f23467)，最终 blob b4d60cbdce72a95cae012e99f5172795cdfecdfd。只修改既有主稿与台账。
- II：按 New.Main 的实际尺度 m∈[√x,2√x]、a≥xb、f≤φ(N₀)x^11(log b)^(1/5)、(log b)^100≤x、log N≤30m log b，固定 N₀ 时充分大 x 有 f≤x^12。N 例外 4mfb log N≤480fa log b≤6fa(log b)^2 log x₁（乘积尺度≥80），接 v0.269 调和和，终端范围内消去例外项的条件性预算。对所有 admissible 数据的统一 HasLogBound 实例仍待核查。
- II：MarkedPrimeType 实际单处预算 (128A_l L/(mp)+J/x^14+x^40)d_C，J=ceil(2mfa/p)，ΣA_l≤fa、|Λ|≤f；m 次乘积除以 C_p d_C（C_p=faL²/p）给 128/L+2m²f/(x^14 L²)+mp/(ax^14L²)+mpx^40/(aL²)≤3，使用充分大 x 的 f≤x^12、m²≤4x、L≥128、x₁/b 极小。恢复 3 loss(p)d_C；保留单算子 HeckeSizes、循环嵌入及 adelic 边的实际前件，不宣告统一版本无条件闭合。
- II：collisionSum 的几何级数上界 2fa/p^o。非服务短素数取 o=1，非短由 IsCollision.ne_and_odd_and_dvd 和 IsServed 的否定给 e≥ceilLogM+1，p^ceilLogM≥m，故 m collisionSum≤loss；full marking 零碰撞需有向覆盖。形式 Hecke 逆系数 q_j=−Σp_iq_(j−i) 整，取系数接 transfer；实际 Satake 因子、uniformizer character 及 p^δ 重标整性开放。移动 t_l=p^(A_l−δ)Σc_iT_i，列表归纳抵消 ΣA_l，逐层归纳 C_jY^j，消费 gaugeLe_chain 与局部 raising。用 sum_lowColumns_le 和 le_jetExponent 的实际公式相减，full marking 惯性 χ_K=−1、碰撞零，得到 2loss−gain；空标记得到 m collisionSum+loss−gain；乘 p^J 后得 loss−gain。served 取 S=Y^mA+p^JA，unserved 取 A，普通素数 β≤0；注意 β<g−err+1 不能直接推出 β≤g−err，nonsplit 用 loss≥1 的余量。子模先于 twist/good datum，N 的 Fourier 算子仍为前件。实际 couplingCount、lowColumns、jetExponent、局部 Weil/raising 与 N Fourier 整性待重构，A 未整体闭合。
- III：NearTerms.siegel_lemma 取维数2余维1，消费其非零正交格点 X_T 及 ||X_T||^(2f)≤(8f rd_E)^f Δ(T)，不同 T 给不同向量。最小距离1，实维4f，半径1/2开球给半径R格点≤(2R+1)^(4f)；二进层求和≤5^(4f)/(1−2^(−2f))≤25^(3f)，故条件性直线倒数和≤(200f rd_E)^(3f)。只证明实际需要的余维1计数；Siegel 正交格子、covolume 和最小范数前件仍须核验，局部 Bessel 核与头权预算开放。
- IV：本轮未完成新的 Jacobi/Artin/Kolyvagin 深层推导，保留 v0.268 的条件性消去链及未闭合依赖，不虚报进度。
- 核读上游 New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8；New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547；New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a；New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473；New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48；New/Filling/NearTerms.lean bd8a969f8d1bda48ca0468c28a8a62bc78e280ce；定位 New.Main 尺度及 LiveSum.IsServed、jetCeil、loss 声明。
- 主稿108237→115300字符，增加7063；32标签唯一、13处引用有目标、66对环境正确嵌套，标题已核对为 v0.270。实际容器 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote github.com DNS 失败；8f64e65 的 combined status 与连接器工作流查询为空。未取得完整编译输出，不推送未经验证 PDF/log。I、V 纸面闭合待独立复核，II–IV 未整体闭合，不宣称 GRH 独立中文证明完成。


### v0.271 — 精简版第十五层：jetExponent、Hecke 重标、余维一 Siegel 与 Artin（2026-11-26）

- 上游仍固定 72fead102f663d5c7a407964a13dc0cf9d977207，实际最新核对一致。主稿提交 [36abc8e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/36abc8e4e284b37ad20749ea8c8b7ce42f685ed7)、[35741a3](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/35741a310b1548ed7003d041d3398ab7b04f0fbd)、[aa0e43b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/aa0e43b4cee09268277cb5b355eca296a2bfc952)，最终 blob f6c0555f255667ff2705d8c6d3c4e4de2ed94952。仅修改既有主稿和台账。
- II：core:compact-jet 按实际 couplingCount=min(tσ/p^e,rσ'+tσ')+rσ/p^e+min(Bσ/p^e,Bσ')。u=a/(pm)，消费真实 kw≤B≤kw+x^60、r≤w+x^60；正指数 r/p^e≤u，第三分项加正部≤B/p^e+u，第一分项分非top、排除top、非碰撞top、碰撞top；e=1 排除top 的补偿 a/x₁ 由 min(a/p,wσ') 支付。总余量≤4u。e=0 仅 p=d，σ'=−σ，两处不同时为top或thick，固定 d 的尺度给所有 r≤u 及非thick B≤u，故 C≤3u。尾部无 coupling，正部由几何级数控制。ω=(1−χ_K)/2，liveSum 与 gain 结合，n³≤u、5(log_p N_B+1)≤(log b)² 得实际 jetExponent 下界。充分大 x 的尺度已显式列出；统一 admissible 常数与 lowColumns_lowBoxes_bounds、sum_lowColumns_le 仍待核查。
- II：Hecke transfer 的重标 y(e,i)=p^[d_l(n_(j+1)−n_e)i]q_l^choose(i,2)，q_l=p^(2d_l)，2d_l≤f。实际 P(U) 因子 1+U q_l^s p^(d_l n_j) ξ_(a+1)，消费源 norm_padic_eq_prod 与 sum_inducedPlace_sub_star_eq_zero 给 |ξ|_p≤1。形式逆整，重标系数 p^δ y(j+1,i)/y(0,r_p) 指数非负，因为 log_p y(0,r_p)=d_l r_p(n_(j+1)−k+r_p−1)≤δ=r_p f(n_m+r_p)。共同系数只依赖 j,l,D,twist。单步 theta pairing/Satake 转移、实际字符局部权公式与 raising 前件未独立证明，不宣称 A 整体闭合。
- III：频率预算所需 k=2,s=1 特化，有限 adelic 酉 u 格子中原始列 z 的正交列 (−bar z₂,bar z₁) 原始且 Gram 同一，Δ(T⊥)=Δ(T)。以有理列 y 及分式理想 I 表示正交格子，Δ=N(I)∏||Φ_v(y)||²，经典 Minkowski 嵌入 covolume 给 V⊥=2^−f rd_E^f Δ(T)。第一凸体定理在实维2f 的球给非零 X_T，||X_T||^(2f)≤(8f rd_E)^fΔ(T)，仅需余维1而非一般 Minkowski second。非零格点的全正代数整数 Gram 域范数≥1，故范数≥1，接 v0.270 分离球计数得 ΣΔ(T)^−3≤(200f rd_E)^(3f)。独立复核 genIndex 及经典 covolume 文献定位仍需要；Bessel 局部核及头权预算未闭合。
- IV：纠正历史 v0.268 字符方向，实际 Components.component 的 cocycle 字符为 Υ^−1，Υ=cyc^eψ；奇性与 Sah 公式保持。artin_law_component：m=ℓ^ν,K=Q(ζ_Nm)，z|G_K 为连续同态，Z=2(a^e−1)z|G_K。ℓ 上方取惯性 δ 使 Υ(δ)=a^e（消费实际 cyclotomic 惯性满射及 N 的 ℓ 部分/互素部分），δ 与 g∈D_A∩G_K 的交换子位于完整 cyc 核与 cycloGalGroup N，shaLocalSet 给零值；Sah 得 (a^−e−1)z(g)=0，即 (a^e−1)z(g)=0。非ℓ处不分歧，非q处若分解群被杀或 y/r^m 为单位且 r 固定惯性，赋值为 m 的整数倍，贡献零；无限处由2杀。主 idèle 全局 Artin 求和，只剩完全分裂 q；处 σ_u^−1 B 的赋值 ord_B(σ_u y)=k_u，Frob σ_u^−1 φσ_u 的 z 值=Υ(σ_u)z(φ)=u^eψ(u)z(φ)，恢复 Σ k_u u^eψ(u)·2(a^e−1)z(φ)=0。以经典局部/全局互反与惯性满射为前件，不假设 GRH；Jacobi 族赋值、Kolyvagin 下降、统一 Selmer 检测点长度仍未完成。历史字符措辞同步校正。
- 核读 New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547；New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b；New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a；Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b；Lib/Cyclotomic/Kolyvagin/Components.lean fbd540929083786c70247cfeace76a5ae9454547；定位 NearTerms.siegel_lemma、FirstMinimum.one_le_firstMinimum、SelmerDefs.shaLocalSet 及 WeilDataOfE.q_eq_inert。
- 主稿115300→126205字符，净增10905；33标签唯一、13处引用目标存在、69对环境正确嵌套。首次长模板工具调用失败，未提交；分段提交后成功。容器实际检查 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote 无法解析 github.com。未取得实际完整编译产物，不能推送未验证 PDF/log。I、V 仍为纸面闭合待复核；II–IV 尚未整体闭合，不宣称独立 GRH 证明完成。


### v0.272 — 精简版第十六层：Jacobi 族、Kolyvagin 降阶及标记权平衡（2026-11-26）

- 上游最新提交核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [a10cf00](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a10cf0011cad949830dd1e33339dc42ff2219dc1)、[7daef82](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7daef82e8fe177ffb10a8285529432815ccc37f1)、[9524ec5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9524ec5d58bfd35d2c6d2dad24bad534ee428629)，最终 blob 51dee73c16309fcef6297edee1d6dd3c74d0b6ed。只修改现有主稿与台账。
- IV：core:compact-jacobi 对应 GaussSums.stickelberger、exists_jacobi_family。经典 G_t G_(-t)=θ(-1)^t q、G₀=−1；模 q 的非平凡字符和为零，故非平凡 t 有 0<v_B(G_t)<1。Galois 作用 σG_t=θ(b)^(-at)G_at，惯性 a=1，故 G_sG_t/G_(s+t) 在非分歧域、赋值为整数，S(t)=v_B(G_t) mod Z 为单射群同态，且赋值为分数部分。定义 j(x)=G_t^c/G_ct、J(x)=j(x)/j(−x)，等变性使 J(x)∈Q(ζ_M)，q 外单位，v_B J=floorDiff_c(x)，复模1；l 挠平移的字符值模 l 为1，给 principalUnits。r 与 c 互素时对代表 (s+j)/r 求 floor 和，常数 (c−1)(r−1)/2 在差中抵消，分布商各有限处单位、复模1，Kronecker 得单位根。消费经典 Gauss 和恒等式、惯性理论及 Kronecker，源 Washington 6.2/15.1 文献定位待复核。接 v0.271 Artin 与 v0.268 消去链，4X² annihilator 有连通纸面推导，仍待独立复核。
- IV：core:compact-kolyvagin 对应 exists_detecting_points_component。m=v_l(X)+1，l>N+e+3 时 CRT 选 a≡1 mod N 且 mod l 原根，a^e−1、a^(e+1)−1、2φ(Nl) 单位。反设 m 个检测点不存在，任意 ≤m 合格素数 T 可取非零 l-扭 z 杀全部其分解群。J(T) 为 Y(T)[l]⊂Y 且各素数合格；消费 reciprocity_mod_ell，在 z 不杀 q 时扩张 J(T∪{q})。有限 Y,Z 预选 Chebotarev q(y,z)，再选 p₀ 同余模 Nl^m∏Q 且不被 z₀ 杀。消费 exists_kolyvagin_cocycles，降阶 i=m→0：y=l^(i+1)κ_S∈Y，若非零，Sah 与预选 q 给同时非零 Frobenius，扩张 J 并由上层归纳使 l^(i+1)κ_(S∪q) 的 q 惯性为零，与 Frob–inertia 关系矛盾；故 l^i κ_S 为 l-扭，J(T) 给在 Y。底层 κ∅∈Y 迫使 F_m=0，F_m|(a^(e+1)−1)X 得 X=0 mod l^m 矛盾。明确有限性、reciprocity_mod_ell、exists_kolyvagin_cocycles 是未独立重构前件，小素数 ray class 与 CM 分量传递亦开放。检测点证明并非无条件闭合。
- II：served 非短素数用 2-adic LTE、s≥2log₂m 得 m|ord(−p)；模 N₀ 的奇阶循环群不含 −1，标记及其共轭处的嵌入均非 thick；消费 inducedPlace_eq_or_star_iff 与惰性处 Frobenius 对应，g=−p 置换交换两组、权相同，恢复 sum_inducedPlace_sub_star_eq_zero。full marking 中碰撞两处诱导共轭，必有一处排除，故零碰撞；选 g^o₀ 的共轭 top 得 full marking 存在性的组合部分。源 h₂=r^8、h=2h₂、t=5r、k+m=r+1、roundUp 误差 <N₁，wσ+h₂≤w_j≤wσ+N₁+(2j+1)h₂≤wσ+x^42（充分大 x），k 高度列供给下界，其余高度至多 h 列；rσ≤wσ+x^42+n h，Bσ≤kwσ+kx^42+n²h，实际 n=O(x^(11/2)),h=O(x^40) 给误差≤x^60。标记偶处 w=a/x₁，p<m 时 R=O(log x)、Rp m/x₁→0、Rx^60/u→0（u=a/(pm)）；p≥m 时 R=1,o₀=1，全部标记偶处为 tops。故 Rrσ≤u+1_top a/x₁，δ_p=Rf(n_m+R)≤u，|Λ|≤f，得到 sum_lowColumns_le 的终端范围版本。统一 admissible 尺度与局部 Weil raising、theta pairing、N-adic Fourier 仍开放，未宣布 A 整体闭合。
- III：本轮没有新增 Bessel 局部核证明，保持 v0.271 的 Siegel 计数状态。
- 核读上游 Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf；Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b；New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a；New/Data/Weights.lean 8749d68da003347685ca36817b32cafda51a3a6a；核对 New.Main、AdmissibleData 的尺度定义。
- 主稿126205→136526字符，增加10321；35标签唯一、13处引用有目标、74对环境正确嵌套。实际容器检查 /usr/bin/xelatex 存在，lean 未在 PATH，git ls-remote 报 Could not resolve host: github.com。未取得完整 XeLaTeX/Lean 编译产物，未推送未经验证 PDF/log。I、V 仍纸面闭合待独立复核；II–IV 未整体闭合，不宣称 GRH 独立中文证明完成。


### v0.273 — 精简版第十七层：模素数互反、Kolyvagin 导数类与统一奇部长度（2026-11-26）

- 上游最新提交核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [0d62d8c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/0d62d8c2f685eb452108f8f788941aa6a73ccdff)、[2357b70](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2357b708a4708a08a34d3b43d7eb6ea94f3aea45)、[5a48287](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5a48287303e83f9d646293bced92a0470e9ef43b)，最终 blob cb7168af6a431aea4a46084a82c0c0514ff9fd04。仅修改现有主稿与台账。
- IV：core:compact-reciprocity 对应 reciprocity_mod_ell。K=Q(ζ_Nl)，W=Oκ(τ)⊂M[l]，选择 F_l 基 b_i 并把坐标泛函延拓到 M[l]（非 O 线性）。Kummer/Hilbert 90 得 r_i 与 y_i=r_i^l∈K，按真实惯性消失满足 Artin 局部前件。k_(i,u)=ord_B(σ_u y_i)，A_i=Σ k_(i,u)u^eψ(u)，Artin 给 A_i·2(a^e−1)x(φ)=0，故 A_i∈极大理想。τ 在 q^(1/l) 上的指数 j 给 j k_(i,u)=f_i((u^eψ(u))^−1 κ(τ))，使用 κ 正次 e+1 字符、x 逆次 e 字符及单位根共轭的 u 因子。基坐标求和得 φ(Nl)κ(τ)=Σ_i A_i j b_i∈mW，φ(Nl) 为单位，Nakayama 给 κ(τ)=0；不除以 j。消费经典 Kummer、Hilbert 90、Hensel 与 v0.271 Artin，待独立复核。
- IV：OddShaBound 的 hZ/hPhi：H=G_E，H₀=G_Q(ζ_N)，b(u,g)=u(cgc⁻¹g⁻¹)u⁻¹∈H₀ 且 cyc=1，zψ(g)=Σ_t Υψ(s(t))x(b(s(t),g))。左乘 H₀ 截面变换因 cocycle 共轭与 Υ 抵消；b(u,gg')=b(u,g)b(ug,g') 给逆字符 cocycle；局部共轭条件及 b(u,c)=1 给 component 消失。字符和 Σψ zψ(g)=φ(N)x(b(1,g))，对 g∈H 为−2φ(N)x(g)，对 cgc⁻¹ 反号；所有奇字符消失时偶分量不变，故 4φ(N)x=0。应用于 4X_e²x 给 Y_e=16φ(N)X_e² 杀 shaOdd，不在小素数除以 φ(N)。大素数点集 b(s(t),γ_(ψ,i)) 至多 φ(N)²(v_l(X_e)+1)≤y²(y⁶+1)≤y²⁰。
- IV：core:compact-frob-inertia 对应 exists_kolyvagin_cocycles。m=l^n，M₀=Nm，选 my_x=J(x)（乘法群加法记号），μ F(g,x)=γ y_x−gγg⁻¹ y_x，m 杀该差，根选择无关；若 J 的组合为单位根，则 F 同一组合为0，保留分布仅差单位根。Λ_S(d) 按 a^eψ(a)∏(L_q(b)−d_q) 求和，L_q 满射至 Z/m；变量乘 u 的置换给 Υ(u)^−1 与偏移 L(u)。改变一个偏移的差由分布化成 Λ_(S\q)(F(qx)−F(x))，q≡1 mod M₀，较小 S 归纳给偏移无关。F(gh,x)=F(g,x)+cyc_m(g)F(h,g⁻¹x)，加权给正字符 Υ_* cocycle。非指定惯性固定分母单位根及局部单位的 m 次根，故消失；γ 值为0。p₀ 上方 tame generator 给 F(τ₀,x)=aγ k_x−k_(aγ x)，k_x=floorDiff，底层给 (Υ_*(γ)−1)F_m=0。
- IV：实际 Frobenius–inertia 传递：q∉S，取 L_q(v)=1，τ 的 q-cyclotomic 类 v⁻¹；y_b=y_(x+b/q)，t_b=τ⁻¹y_b−y_(vb)∈μ_m，t*=φ⁻¹y_(qx)−y₀∈μ_m。D=Σ L(b)(y_b−y_(vb))，重排系数模 m 为1，且 m(y_b−y₀) 为 q 上方主单位，故 D≡Σ_all y_b−q y₀。η=Σ_all y_b−y_(qx) 为单位根。先在 A 用惯性/算术 Frobenius 剩余作用得 η+t*−ΣL(b)t_b≡0；该单位根为 q 幂阶，故亦在 A'=γ⁻¹A 为主单位。再比较 γ⁻¹μ F(τ,x+b/q)≡y_b−y_(vb)−t_b、γ⁻¹μ F(φ,qx)≡y_(qx)−q y₀−t* 于 A'，得 ΣL(b)F(τ,x+b/q)=F(φ,qx)，因为 m 阶单位根在 q 剩余域约化单射。作用 Λ_S 并消偏移得 κ_(S∪q)(τ)=κ_S(φ)。不将 J 分布当成严格等式；消费驯分歧与 cyclotomic 惯性满射，待独立复核 Frobenius 方向及源量词。
- IV：小素数检测与有限性：全虚数域 F 上 m₀ 扭同态通过有限 idèle 商（F^×、S 外单位、S 内 m₀ 次幂），其阶整除 h_F∏[F_v^×:(F_v^×)^m₀]。循环生成元的 Galois 提升给检测。取 F=Q(ζ_M),M=Nl²，m₀=l，局部乘法群结构给指数≤l^[d_F+2|S|]≤l^(3d_F)，包括 l=2。Minkowski 类代表界、cyclotomic 判别式≤M^d_F、范数 n 理想个数≤n^d_F 得 log₂ h_F≤4M³。G_E/G_F 代表≤M，合并检测点≤M+4M³+3M log₂l≤8M³≤y²⁰（M≤y⁵,y≥4）。l 扭 cocycle 在 G_F 上同态，检测限制和商代表；对 l^ν 扭用乘 l 归纳，同一测试集与 O,e,ν 无关。有限系数 cocycle 有限性同理由固定有限 cyclotomic 扩张及局部幂指数有限得到。该替代证明只检测 l 扭，再归纳，避免复写一般 m₀ 指数计数。
- IV：结合 v0.272 降阶、v0.271 Artin、v0.268 消去、v0.266 Stickelberger 整数、v0.265 长度直接和注入，大小素数共同点数≤y²⁰，length shaOdd≤y²⁰ v(Y_e)≤v(X₀)，X₀=h_E∏Y_j^(y²⁰)≤2^(4y²⁷)h_E；e=0 直接用理想类群。这是 exists_length_shaOdd_le 的连通纸面子链，仍须独立复核全部经典类域论、局部单位、Gauss 和等输入的适用性及精确出处；不是整个 IV 闭合。Taylor–Wiles 素数三角、fit family、Ribet 分母、真实 lift 体积与高度尚待重构。
- II、III 本轮未新增局部 Weil、Bessel 核证明，保留 v0.272 / v0.271 状态，不虚报进度。
- 核读上游 Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b；Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195；定位 Lib/ClassField/Global/Avatars.lean 的 index_pow_at_places_le、exists_detecting_points_hom，Lib/General/NumberTheory/ClassNumberBound.lean 的 classNumber_le，Lib/ClassField/GreenbergWiles/SelmerBasic.lean 的 finite_unramified_cocycles 及 SelmerDefs.shaOdd。
- 主稿136526→150775字符，增加14249；37标签唯一、13处引用目标存在、78对环境正确嵌套，实际回读版本 v0.273 与 blob 一致。容器实测 /usr/bin/xelatex 存在，lean 不在 PATH，git ls-remote github.com DNS 失败。5a48287 combined status 与 PR 触发工作流查询为空；该接口不覆盖全部 push 工作流，不可据此断言没有运行。未取得完整编译产物，不推送未经验证 PDF/log。I、V 纸面闭合待独立复核；II–IV 未整体闭合，不宣称独立 GRH 证明完成。


### v0.274 — 精简版第十八层：Taylor–Wiles 三角递归、原始关系及实子域计数（2026-11-26）

- 上游最新提交核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [773a63a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/773a63a0980acd110dd7697603e720dafb772384)、[e413c2f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e413c2ff8b01d333cdbad2b04aa54fbc724159d2)，最终 blob 17a06a41221871b65ea4e299fd3fb90f0e924449。只修改既有主稿与台账。
- IV：exists_primitive_relation 的独立有限模证明：R=Z/l^r，F(n)=(n·p(·),(n_tj)_j)，C=im F，K=ker F；若无单位坐标的零关系则 K⊂lR^I，故 C/lC≃F_l^I，|C[l]|=l^|I|。C[l] 注入 Hom(Y,F_l)⊕F_l^k，基数≤|Y[l]|l^k，和源 |Y[l]|l^(k+1)≤l^|I| 矛盾。未假定 Y 自由或饱和。
- IV：core:compact-triangle-filter 对应 TrianglePrimes.exists_isPrimeTriangle。J 为正 twist 类型与检测集 p 的字典序积。取 K=ker cyc mod l^ν，H 为所有 IsLaw 评价的整数提升子模；同类型旧坐标的投影 H_I⊂Z^I 为自由格子，选基、提升及实现元素 u_a。消费 exists_isLaw（杀各 u_a、在 w 取单位值），按整数基展开 w 的评价，取 w'=w∏u_a^(-n_a) 杀同类旧关系而新关系仍为单位。对异类型 a 施加 D_a(v)=γvγ⁻¹ v^(-B^(a+1))，B 代表 cyc_m γ，类型 d' 的评价乘 b^(d'+1)−b^(a+1)，不要求 D_a 为群同态。逐因子消去所有旧关系，新值为单位乘 b^(t−1)Π_(a≠d)(b^d−b^a)。由每差|l^h、4|b−1|l^h、N+t<y 得 (l^h)^3Π差|l^(yh)，故 4Π差 及 4(b^d−1)^2 均有足够预算。约化到 R 后仍整除，不在商环除以零因子。
- IV：g_i=(γ⁻¹ i)^−1(iγ⁻¹)，v=δ^(l^ν)g_i conj(g_i)u conj(u)^−1。K 上 m 扭同态杀 δ^m，奇关系值=2z_k(u)，无新增分歧偶 cocycle 值=2x(g_i)。有限标量 R 值 cocycle 的局部常值开条件有限交；任意 O 值偶类经加法泛函降到 R，利用 Q/Z 字符分离点推广，不对无限系数环取无限开集交。消费真实 mostFrobeniiAt 与 W 假设、有限处逃逸和 degree-one 接口，选 φ_j 同时满足上述条件并避开旧实素数和例外处；注意 z_j(φ_j)=2z_j(u)，故整除 2z_j(φ_j) 需因子4。早期 tame 值为0 通过惯性生成元缩小分歧集，早期同类 Frobenius 值0及晚期奇关系零值使 IsLaw.reciprocity 给 step：l^(yh)x(τ_j)=0。a=γ⁻¹，D(g)=cyc(g)^(-d)−1，z=2x，B(g)=D(a)z(g)−D(g)z(a) 是不分歧于 l 外的同一 twist cocycle，z(g_i)=−χ(ai)^−1 B(i)，由检测集得 B=0，coboundary 成立。prod_dvd 与成本 (|J|+|p|)yh≤y²²h（小素数检测集≤y²⁰；h=0 自动）均重构。仍消费 exists_isLaw、Frobenius 滤子及局部 tame 接口，三角尚非无条件闭合。
- IV：ReciprocityLaw.exists_isLaw 的降维及局部数目：G_(E+) = G_E ⋊ <c₀>，p(g) 为 G_E 分量，κ=cyc∘p 连续乘法字符且 κ(c₀)=1；源稳定不分歧的整单位差排除非平凡共轭惯性，l=2 时 κ 模4为1。实子域 twist A=R(κ^(−e))，S=旧同类实素数∪l 上方处，s₀,s_l 分别为点数，f≥4。消费源 exists_split_primes_relations、card_mul_pow_le、card_trivialised_of_isHigmanProjective 的精确计数（额外两 split places 用于单位根和 procyclic 生成元检测，给 l^(D+3)），得到 |Z|l^(s₀+s_l+f)≤l^(D+3+s_l)：旧处局部零条件基数1，l 上方 cocycle 通过 κ 紧 procyclic 像分解，由生成元值决定，l 扭系数基数 l。消去并用 k≤s₀,f≥4 得 |Z|l^(k+1)≤l^D，接原始关系引理。实际 π 与 n 的函数 z(g)=n(π(res(g)^−1)) 有源共轭权 cyc^(e+1)，c₀ 在 A 作用平凡而单位根上−1给奇性，保留逆 Frobenius 约定。偶 cocycle 经标量泛函及 p 扩张到实子域，2X 在旧处及 l 上方核满足零条件，消费源关系互反与 tame 比较，给 IsLaw.reciprocity。Greenberg–Wiles 特定 trivialisation 计数、真实关系构造、局部 tame 比较尚须独立核验，不把一般 Selmer 维数公式当作已核实替代。下一步应沿 SelmerRelations 与 ProjectiveCount 反向核查。
- II、III 本轮未新增局部 Weil 或 Bessel 核证明，保留 v0.272/v0.271 状态；IV 的 Ribet、fit family、实际 lift 体积高度仍未闭合。
- 核读 New/Selmer/TrianglePrimes.lean b827965b6067ce391e85efd83fcc919fcd75848c；New/Selmer/ReciprocityLaw.lean 7b82ced3dd3ff2be7eedbfa63f92f2f743093223；New/Selmer/Corepresentable.lean 3e401695d96b8ea826d60dadf0174d366f85d37c；Lib/ClassField/GaloisCohomology/DiscreteUnits.lean 8f36777d8514e71b861507c96eee9d56f6d8fa61；Lib/ClassField/GreenbergWiles/SelmerRelations.lean a4ec7652040bfb6e7149d286104b4d13c82bf211；定位 ProjectiveCount.card_trivialised_of_isHigmanProjective、ProcyclicImage.exists_procyclic_generator。
- 主稿150775→160748字符，净增9973；38标签唯一、13处引用目标存在、81对环境正确嵌套。回读标题 v0.274、blob 一致。本轮容器实测 /usr/bin/xelatex 存在、lean 不在 PATH，git ls-remote 报 Could not resolve host: github.com；e413c2f combined status 与仅覆盖 PR 触发的 workflow 查询为空，不能推断全部 push 工作流状态。未取得完整 XeLaTeX/Lean 编译产物，未提交未验证 PDF/log。I、V 纸面闭合仍待独立复核，II–IV 未整体闭合；不宣称独立 GRH 证明完成。


### v0.275 — 精简版第十九层：Kummer 对偶、Greenberg–Wiles 计数及 split primes 互反（2026-11-26）

- 上游最新核对仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [1df6b20](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1df6b2021fd7ac17d6230946cc39e70fd8e3c35d)、[35da24b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/35da24b8a80e5daf1201cd5bd4d893352ef9734f)、[0ad921f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/0ad921f1532483511bef79457b33f36dd329fe49)、[be54fac](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/be54fac7bfbda4aa8a20dd84d86b71345e1cc723)，最终 blob 72cc9fdb846261e5c8982939e3a82a8854a293a2。只修改既有主稿与台账。
- IV：core:compact-kummer-dual 对应 Avatars.exists_kummer_chars。全虚 F 含 μ_m，S 含 m 上方处且生成类群，有限 idèle 商 C_S 由 S 局部乘法群模 m 次幂再模 S 单位像得到。局部指数 m|μ_m(F_v)|·|m|_v^−1、乘积 m^(2|S|+2r₂)，Dirichlet 单位模幂基数 m^(r₂+|S|)。若 S 单位在全部 S 处为 m 次幂，Kummer 扩张处处不分歧、S 完全分裂，由 Hilbert 类域及类群生成条件必平凡，故局部对角映射单射。C_S 阶 m^(r₂+|S|)，Kummer–Artin 字符注入其等基数对偶故满射；正交 idèle 可写主元素乘 S 内 m 次幂及 S 外单位，供逆向实现。
- IV：card_mul_pow_le 的实际平凡化计数：T 为水平处，S⊂T，定义 Φ 从 Y×V^(T∪∞) 到 Π_(s∈S)J_s × V^(T\S)，分别取 z−d⁰a 的局部限制及 Frobenius 值。核在各处的 z 为相应 coboundary；T\S 用不分歧及拓扑生成元，无限处用 V 作用平凡与 z(c)=0。以 f(gx_s)=g a_s−z(g) 延拓为全局平凡化，核单射；比较核像基数，消去 |V|^(|T|−|S|)，得 |Y||V|^(|S|+f)≤|V|^kΠ|J_s|。局部有限性由局部有限幂类群及有限商代表，不循环假定全局有限。
- IV：ProjectiveCount 的一维模 l 必要特化，不展开一般 Higman 投影。U 为作用与模 l cyclotomic 共同核，Δ=Γ/U 的阶| (l−1)²，素于 l。C 为水平单位群，β(y)_(i,g)=b_i(gy)，根检测使 C/lC→F_l^(I×Δ) 单射。j: V^D⊕V^Δ→Hom_Δ(C⊕Z,V)，j(a,v)=Σg⁻¹a_i b_i(gy)+nv；线性延拓后素于 l 平均给满射。正向互反给 tame 评价 r 的像在 ker j，且 ker r 的 z|U=0。有限群 cocycle 皆 coboundary，核基数=|V|/|V^Δ|·|Map_Δ(X/U,V)|。Dirichlet 对数嵌入给无挠单位格子⊕Z 与场所置换格子相同的有理特征标；一维字符 Teichmüller 提升、整平均幂等与特征标迹给等变 Hom 基数相同。乘核像得 |T|≤|V|^(D+1)。额外两处：U₀=G_E∩ker cyc mod l^r，原 Frobenii 检测 U₀ 固定水平单位的 l^r 次根；若全部原处固定 r₀，则 U₀ 固定。再以 Chebotarev 在 γU₀（κ(U) 的拓扑生成元）及 c₀U₀（若 c₀∈U，否则另一 γU₀）选两处，固定 r₀ 的开稳定子含 U₀、生成元、κ 核，故为 U。恢复 D+3 指数。明确仅一维特化，消费实际 procyclic 与局部接口。
- IV：SplitPrimeReciprocity 正向与逆向：F=Ω^U，w_(i,g)=g⁻¹B_i，t_g=cyc_m(g)。对平凡化 z，z|U 在水平处分解群及∞零值；若 tame 值全零，类群生成给 z|U=0。任意加法泛函 λ:V→Z/m，Kummer 表示 λz|U 为 α，ord_w α≡t_g λ(g⁻¹z(τ_i)) mod m；S 单位在 w 的 Frobenius 符号=t_g⁻¹ b_i(gy)，全局 Artin 主元素和及分离点给 Σb_i(gy)g⁻¹z(τ_i)=0。反向给 c_(i,g) 正交于所有 b_i(gy)，在 w 取 idèle 指数 t_g c_(i,g)，Kummer 对偶给 α，S 内局部 m 次幂、非新增处无分歧，θ(g⁻¹τ_i g)=c_(i,g)。全虚 F 上 θa 可平凡化，有限和 corestriction 用 h(g,d)=s_d⁻¹g s_(g⁻¹d)，直接核对 cocycle、平凡化、非指定惯性，得 z(τ_i)=Σ_g g c_(i,g)a。源 B¹⊂L 给 Selmer 归属。使用统一 tame 与算术 Frobenius 规范；源逆向约定及真实局部接口待独立复核。
- IV：exists_split_primes_relations 的等价有限分类：选水平包含 F/K 分歧、m、旧处且生成所有有限中间域类群，水平单位的 m 次根群有限生成，取 Γ 正规开 O⊂U 固定它们。I_aux=U/O，每类用非有效 Chebotarev 选不同 degree-one split Frobenius。π 在 U 上商映射，在外延拓为单位类，保持局部常值（此为本稿的必要特化/替代构造）。若 φ_i 与 φ_j g φ_k g⁻¹ 同类，b_i(y)=b_j(y)+t_g b_k(g⁻¹y)，逆向实现取三项系数 1、−1、−t_g（重合相加），得到源 fam：tame 值 δ_ni a−δ_nj a−δ_nk t_g g⁻¹a。零关系 n_i 给 N(u)=n_π(u) 的加性、共轭律 N(gug⁻¹)(a)=N(u)(t_g g⁻¹a) 及 N(φ_i)=n_i。对于其他 split primes Q，按同类的 φ'_j 与 φ_i 作两项逆向实现，在 Q 去掉 x 的 tame 值且将负值移至原 P；剩余属于 Y(P)，得到 ΣN(φ'_j)(x(τ'_j))=0。零关系空间 A 的基数=|V|^D/|im e|，与 card_mul_pow_le 合并得 |Y(∅)||V|^(|S_loc|+f)≤|A||V|Π|J_s|。实际一维 l 扭计数增两处得 |Y[l]| l^(|S_loc|+f)≤l^(D+3)Π|J_s|，接 v0.274 局部条件估计和原始关系。Taylor–Wiles 三角必要子链相连，仍需独立核对 FrobeniusDatum、IsTameGeneratorFor、degree-one Chebotarev、mostFrobeniiAt 与经典文献位置；不能认为独立验证或整个 IV 完成。
- II、III 本轮未新增局部 Weil/Bessel 证明；IV 的辅助扭曲、Ribet 分母及实际 lift 体积高度仍开放。未把此前历史段落的待证明记录静默改成无条件完成。
- 核读固定上游 Lib/ClassField/Global/Avatars.lean dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa；Lib/ClassField/GreenbergWiles/SelmerRelations.lean a4ec7652040bfb6e7149d286104b4d13c82bf211；ProjectiveCount.lean 3e305e3ad3797609b9c4b4783ce7901ce828c3e9；SplitPrimeReciprocity.lean fbfa4f703035c833491594169f2089c01fda3d03；定位 ExtendCharacter.card_hom_lattice_eq_card_equivariant、EquivariantUnits.dirichlet_fixedSUnits、DiscreteUnits.trivialisedCocycles.corestrict_mem、UnramifiedCharacters.exists_openNormalSubgroup_apply_eq。
- 主稿160748→176792字符，净增16044；39标签唯一、14处引用目标存在、84对环境正确嵌套，回读标题及最终 blob 一致。容器实际检测 /usr/bin/xelatex 存在，lean 不在 PATH，git ls-remote 报 Could not resolve host: github.com。be54fac 的 combined status 与 PR 工作流查询为空，不能推断全部 push 工作流状态。未获得完整编译产物，不提交未经验证的 PDF/log。I、V 仍纸面闭合待独立复核；II–IV 未整体闭合，不宣称 GRH 独立中文证明完成。


### v0.276 — 精简版第二十层：共同根单位点、锐 Fitting、斜率下降与辅助反循环扭曲（2026-11-26）

- 核对上游最新提交仍为 72fead102f663d5c7a407964a13dc0cf9d977207。主稿提交 [a4a7bab](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a4a7babf5ffdd8979da3bdb3dc4a6ffc6cc33e4a)、[8303604](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8303604856f81e18f4da3110dcfdd7245cd07df2)、[7413110](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/741311044de1d59271fde77535fae77f23d6daf4)、[f2b5f18](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f2b5f188cdea1b793faee3e8ee0b0da45d7d23c2)，最终 blob d0ee8f1f8ededfc3275ee8495cf3c7e1cc79fa56。只修改既有主稿与台账。
- IV：core:compact-root-point 对应 RootsOfUnityPoints.exists_root_of_unity_eval_large。P=ΠF_i，ρ_j=r^(1/l^j)，W=(1+X)^(l^(j+1))−1，全部根 x_s 范数<ρ_j、导数范数 |l|^(j+1)。假设无共同点则 |P(x_s)|<r||P||_ρj；取 r^A<|l|，a_j=A(j+1)，以 P^a_j 的 Lagrange 余式 R_j 作 P^a_j−R_j=WQ_j。两半径 ρ_j、ρ_(j+1) 上 ||R_j||<||P||^a_j，故 ||Q_j||=||P||^a_j/ρ^l^(j+1)。单调性给 log 范数差≥(l−1)(−log r)/(A(j+1))，调和级数矛盾于整系数上界。阈值独立于次数、系数环分歧度。多变量逐坐标用 d 次根的距离乘积给近1的根，再将该坐标换为 (1+X)^d；首一 D_n 的乘积 Gauss 范数≥r^L，同时保持各 F_(i,d) 的下界。统一 N 取所有坐标步数阈值最大值，得同一 ζ 对全部 d 的赋值≤B_i+δ，首一多项式赋值≤δ。
- IV：exists_corepresenting_coords 的有限商构造：开正规 U 在 W 内，c|U 为 m₀ 扭同态；有限类域商给到 Z/m₀ 的同态有限，核交取全群正规开 V。加法泛函 B→Z/m₀ 分离点，故任意允许的 c|V=0；c 通过 G/V，所有 cocycle/惯性/线性关系形成同一有限秩关系模并含 m₀ 倍自由模。反向坐标延拓给实际双射。exists_sharp_fitting_poly：在测试点 y₀ 选满秩关系格子整基及原多项式行的提升，行列式 F 在该点赋值等于 Selmer 长度，任意专门化的 Selmer 核注入所选行的核，Smith 形式给长度≤v(F)。消费源有限商、连续性及局部约束，需独立复核。
- IV：tilting 的有限长度特化：Z=Σ_s(Y∩ker(sΦ₀−Φ₁))，Φ₁Z⊂Φ₀Z=A；L 为 A 在 O^n 中的逆像，自由，选 σ:L→Z 与 Ψ:L→L 满足 Φ₀σ=p、Φ₁σ=pΨ。避开 Ψ 模极大理想特征多项式的至多 n 个根，sI−Ψ 可逆，故 (sΦ₀−Φ₁)σ 满射 A；核长≤length(Z∩kerΦ₀)≤length(Y∩kerΦ₀∩Φ₁^−1(Φ₀Y))。exists_isPencil 的逐级模数归纳：初始 J₁ 处及固定原分歧长度 C_i 给 |J|+Σlength≤K₁=J₁+Σ(C_i+2n_iJ₁ length(O/ϖa))。固定 helper，选满足旧模预算和 K₁ 的最小新模总长度。若某行超预算而无单位坐标，借 O/a≃ϖO/(ϖa) 归回旧模矛盾；消费 length_le_of_unseen_class 得某新处 φ 评价未包含于放宽后的 tame 像，两模数同时避开至多4n_i+1例外（含0），斜率取逆，旧模不增、新模严格降、其他行斜率0。|J|增至多1与总长度降抵消，矛盾。unseen-class 的 isotropic 界、实际新处邻域前件尚未证明，pencil 仍条件性。
- IV：exists_isAnticyclotomicAt：用 Hilbert 类域与 Chebotarev 取生成类群的共轭稳定水平 T，新处避开 R 及共轭；有限 T 单位生成元 m₀ 次根在指定惯性的正规闭包下固定。Chebotarev 在 W 内取 degree-one 分裂 P、q≡1 mod m₀、固定这些根；单位约化均为 m₀ 次幂，取 F_q^×→Z/m₀ 的满射，杀 T 单位。I_T 与 E^× 生成有限 idèle 群，交为 T 单位，局部字符延拓全局 η，再取 η−η∘conj 得反循环 h；调 φτ^(−h(φ)) 保持 W（选处避开固定开子群的分歧）且 h(φ)=0。消费类域论、degree-one 与 tame 原像，完整 pencil 仍需 unseen-class 的额外 Frobenius 条件。
- IV：length_le_of_drop_ties：y_v=1+t_v(u−1)，u^(l^k)=1 给 l|(y_v−1)^(l^k)、y_v^(l^(k+M))≡1 mod l^M。affine 惯性阶|l^(k+2M)，新处范数≡1 mod l^N、k+2M≤N 给 Frobenius 与 tame 作用交换；(Rφ−1)cτ=(Rτ−1)cφ。非 helper 的 Rφ=uρφ、Rτ=1+t(u−1)，t≠0 时 ρφ≡1，t=0 时右边零；释放 helper 要 u=1。故 tie defect 属 uρ(w)−1 的核，长度增量≤两侧行列式赋值和。两次根点合成：δ(8J₀+2)<η，先定 k 再定 N≥k+2M，再选 pencil；沿 y_v=1+t_v(U−1) 在 U=1 取锐 Fitting 与 Hecke 插值，第一次根 u 控制原预算+δ与首一特征/字符多项式，释放余 ties 增≤2J₀δ，Hecke 逐处增≤8J₀δ。第二次对全变量锐 Fitting、最终插值及 X^d−1 选共同 ζ，增加≤δ，Σv(ζ_v^d−1)≤J₀δ<η。ψ=Πζ_v^h_v，全部 d 共用同一 ψ，得 B_i+η 与原值+8c+η。仍消费实际 IsFamily、IsBalanced、完整 pencil，不宣告辅助扭曲无条件闭合。
- IV：DenominatorBound 的 ribetNormaliser：B_x(θ)=(N_x(γa)−1)−y(N_x(a)−1)+l^jΣθ(g)(N_x(g)−1)。每个非恒定根1的有限 eigensystem 选 g_x 使 det(N_x(g_x)−1)≠0，向 θ 加 Tδ_gx，新行列式最高次系数非零、旧行列式常数项非零，避有限根得到共同自然数 T。非零代数行列式的最小多项式清分母取乘积，得到常数项非零的共同整多项式。实际 diagOp、Ribet 预算与 lift 高度开放。
- 核读上游 New/Selmer/TwistTheorem.lean bdf0bed65edefd067b584695b1fac0b6acbbd754；RootsOfUnityPoints.lean 7c07be15e6c410124a9bc5ecb470e7750ac67074；LinePointPowers.lean 654567bac00341a29102ee3b83266bda10ab22a9；TiltingLemma.lean 62784266136a2936dd6f8d662b79fa051d28c470；Corepresentable.lean 3e401695d96b8ea826d60dadf0174d366f85d37c；DenominatorBound.lean 5889d96fe1a6ad7926e0df09a7d183232f91c534；RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18；定位 RibetCramer.ribetNormaliser。
- 主稿176792→190840字符，净增14048；40标签唯一、15引用存在、88对环境正确嵌套。一次长模板调用因字符串错误失败，未提交；后续分段提交成功。容器实际检查 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote 无法解析 github.com；未获得完整编译产物，不推送未验证 PDF/log。II、III 本轮无新增局部 Weil/Bessel 证明，I、V 纸面闭合仍待独立复核，II–IV 未整体闭合，不宣称独立 GRH 证明完成。


### v0.277 — 精简版第二十一层：镜像各向同性计数与 unseen-class 长度接口（2026-11-26）

- 上游最新提交经查询仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿在原文件内更新：[a28156a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a28156a02eafccc250267b00db56584296c3ffd5)、[032a5ed](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/032a5edeea3507992b47fe4b899497ec3b9ede6f)，最终 blob 82f2ad17de38c2f6e0d779a39aef61cc08ea94d2。
- IV：核读 LinePointPowers.lean（654567bac00341a29102ee3b83266bda10ab22a9）的 card_le_torsion_of_isotropic：取 τ=[g₀,γ]，y(τ)=(1−s)y(g₀) 有单位坐标。固定 d=kτk⁻¹，以镜像等式在 b、bd 之差 D(b,t) 展开四个双线性项，再用 bγbγ⁻¹、b、1 的组合，系数移动到泛函输入，消去常数项和两项；除去单位 1−s² 得 core:isotropic-mirror。矩阵张成性及单位坐标使 tρ(k)y(τ) 生成 V。令 b=cτ，比较 k 与 kg 得 x(cτ) 杀 ΔV；相同商字符先确定 H 上字符，再由 x([u,γ])(sm)=x(u)((s−1)m) 确定 U 上字符。故向 Hom(V/ΔV,Q/Z) 单射，核像计数给 #W≤#V[Δ]。为源公理下纸面代数证明，尚未独立专家复核。
- IV：核读 TiltingLemma.lean（62784266136a2936dd6f8d662b79fa051d28c470）及 Corepresentable.lean（3e401695d96b8ea826d60dadf0174d366f85d37c）、SelmerRelations.lean（a4ec7652040bfb6e7149d286104b4d13c82bf211）。精确核对 exists_split_primes_relations 的基数式 #Y(#V)^(|T|+f)≤#W #V Π#L_v；利用 γ 评价满射和有限 DVR 模基数—长度转换消去共同 d，再用 ties 下局部长度在 S 内不增、S 外至多 d，以及 IsBalanced.local_length_le，条件性推出 length(X)≤β。共同新素处镜像等式、hasFewCocycles_of_central 和 exists_conj_side_detects 实际供给仍需逐项复核；不把 length_le_of_unseen_class、exists_isPencil 或辅助扭曲标为整体闭合。
- 主稿190840→195701字符，净增4861；41标签唯一、17处 ref/eqref 目标存在、93对环境正确嵌套。当前容器 xelatex=/usr/bin/xelatex，lean 不在 PATH，git ls-remote 实测无法解析 github.com；未取得完整原稿的容器副本，未完成本版 XeLaTeX 或 Lean 重放，不提交未验证 PDF/log。I、V 为已有纸面闭合待独立复核；II、III 本轮未新增局部 Weil/Bessel 证明；IV 尚有镜像输入、Ribet 分母和实际 lift 体积高度等开放项。不宣称独立中文 GRH 证明完成。新增文件0。


### v0.278 — 精简版第二十二层：镜像互反律的共同见证（2026-11-26）

- 上游最新提交经重新查询仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。中文主稿提交 [f4f81b4](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f4f81b4a63bdc41f72dcf48d0a34135ae51e41a0)，blob 2127955965ddcead9a79285b3e51978485cbde34。
- IV：TameCocycles.lean（0c8ac30cf6a6b0307f199f1a1594245729ff49bf）exists_conj_side_detects 的局部证明重构：惯性平凡、系数被 ℓ^M 杀且 p≠ℓ，野惯性像零；tame 生成元决定惯性值，共轭 cocycle 恒等式传递到全部上方处，另消灭 Frobenius 即消灭分解群。现有 tie 将 tame 评价由 Frobenius 评价决定，故局部限制像注入 V，长度≤d；没有除以可能非单位的斜率。
- IV：TiltingLemma.lean（62784266136a2936dd6f8d662b79fa051d28c470）镜像供给：U=ker(ρ mod ℓ^M)∩ker(cyc mod ℓ^(M+1))，K 为 γ、γ^{-c} 的正规闭包，H₀=[K,G]∩U，H=H₀∩c^{-1}H₀。由两个标量及 Abel 字符核验 [g,γ]∈H。helper tame z₀ 与 c(z₀)∈U；z₀h 落于允许惯性的正规闭包，选局部常值邻域同时保持 D(g)=x_w(g)(t y(g))、D(cg)、旧字符及两侧表示核；exists_isAnticyclotomicAt 给新分裂处并避 T'，旧字符在交换子群平凡，新字符在旧非 helper 分解群平凡，任意新增斜率均满足 IsPencil。
- IV：SplitPrimeReciprocity.lean（fbfa4f703035c833491594169f2089c01fda3d03）exists_apply_eq_nsmul：unseen-class 给同一 x' 的双侧 tame 评价等于 y 的双侧 Frobenius 评价；对 (x'(u),x'(c(u)^{-1})) 取同一整数 k，不能分别取倍数。δ^{-c} 规范化由共轭反转单位根与取逆两次负号抵消。对两处及 tkx' 应用源互反关系，算术 Frobenius 共轭侧为 cφ（不是其逆），得到 D(φ)−D(cφ)=0，传回 D(z₀h)=D(c(z₀h))。结合 v0.277 代数计数与长度消去，镜像供给已纸面展开，仍消费 split-primes 关系定理及中心元 cocycle 基数界。
- 核读 GreenbergWilesBound.lean（ddd24b83ab5ad751a37cf473fec89994838c2746）hasFewCocycles_of_central：r=M+1，γ 的 cyclotomic 字符为1，ρ(γ)−1 可逆，交换子在 U；在根检测供给下得 (#V)^(|ι|+1)。本轮仅核对调用前件，不声称该一般形式已独立证明；已有 v0.273–v0.275 的相关特殊系数与 Kummer 资料可供继续合并。经典文献引用的精确覆盖仍待核实。
- 主稿195701→201195字符，净增5494；41标签唯一、18处 ref/eqref 目标存在、94对环境正确嵌套。一次字符串模板错误未产生提交，修正后成功。容器实测 xelatex、latexmk 可用，lean 不在 PATH，git ls-remote 无法解析 github.com；未完成全稿编译，未推送未验证 PDF/log。I、V 仍为纸面归约待独立复核；II、III 本轮未新增局部证明；IV 尚有 Greenberg–Wiles 型供给、Ribet 分母及 lift 高度等义务。新增文件0，不宣称五大板块全部闭合。


### v0.279 — 精简版第二十三层：一般中心元平凡化计数（2026-11-26）

- 上游经重新查询仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。仅在现有主稿内重构：[c07352f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c07352f906cd35838927087cc79012c9fe01ddab)、[4d9b822](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4d9b82295ba471e386dfa3899ec31ed2f09559e9)，最终 blob 350e5b29fbecdc4a1a27f09f6254246a1b7d542d。
- IV：核读 ProjectiveCount.lean（3e305e3ad3797609b9c4b4783ce7901ce828c3e9）card_trivialised_of_isHigmanProjective。不同于 v0.275 一维素于 ℓ 特化，采用 Σgτg⁻¹=1，不除以有限群阶。根检测的弱形式 (γ−1)r∈C 给等变泛函消去 ker β，延拓后以 Higman 迹等变化得 j 满射；ker r 中 z 通过有限商，平凡化 f 经迹产生 coboundary，基数为 |V|/|V^Δ| × |Map_Δ(Z,V)|。逆向互反的系数统一取 [τ(g⁻¹a_i)]_k，对 Σb_i(gy)g⁻¹a_i=0 施加 τ 取坐标，再按同一 g 索引实现并求和；第二次提交修正第一次文本中多余的逆元换元。
- IV：核读 ExtendCharacter.lean（598c351eed649151dc52a7a0da55d08b006671f6）card_hom_lattice_eq_card_equivariant；Dirichlet 水平单位实表示同构仅用于整数矩阵特征多项式比较，Higman 投影模 ℓ 约化为幂等，根1重数给等变 Hom 维数，不假定整格子同构。γ 固定 μ_ℓ 且 γ−1 可逆时，等变泛函杀单位群 torsion。正向互反给上界，全虚逆向实现给精确等号。
- IV：核读 ProjectiveModules.lean（284b9007cf1c69d6bfd81a4896aa55ca42684ea6）devissage_induction、exists_permModule_isHigmanProjective、eq_one_of_isHigmanProjective。短正合列的平凡化数据核按坐标识别；正规 ℓ 群的非零固定 ℓ 扭子模用轨道计数获得。在 Sylow 正规化子 B 中，[G:B] 素于 ℓ，提升 eD 处，弱根检测由原根检测及 γ 固定 μ_ℓ 得到，先给 B 的上界，再用 A 嵌入正则函数模、Higman 等号与两端上界迫使 B 上模 ℓ 正合。对 G 上的商模数据，限制 B、提升、corestrict、乘 e⁻¹ 得原数据，故 Φ(A)=|T_G(A)|/|A|^(D+1) 乘性。
- IV：仿射超平面 X_i={u∈F_ℓ^(Δ/Z₀):Σu=i}；X₁ 上单位坐标权的迹为1，X₁×Q₀/K 函数模具有 Higman 性质。X₀ 与 X₁ 的两个截面相差正规 ℓ 群平移，经其固定向量过滤逐商相同，因此乘性不变量相同。X₀ 含固定点，按稳定子阶归纳得 F(Q₀/K)=1，取 K=Q₀ 即 Φ=1。再按 ℓ 扭子模逐级化简得一般有限 ℓ^r 扭模上界。
- IV：核读 GreenbergWilesBound.lean（ddd24b83ab5ad751a37cf473fec89994838c2746）、DiscreteUnits.lean 的 corestrict_mem 与 card_le_of_isShortExact。与 v0.275 Kummer 互反、有限关系供给、v0.277 各向同性计数、v0.278 镜像供给合并，中心元计数及 unseen-class 必要子链已有条件式纸面推导；仍须独立核对 split places 提升、统一水平局部条件及 Kummer 规范化，不宣告长形式 C 或 GRH 无条件闭合。
- 主稿201195→209550字符，净增8355；41标签唯一、18处引用目标存在、94对环境正确嵌套。容器本轮实际检测 xelatex=/usr/bin/xelatex、latexmk=/usr/bin/latexmk、lean 不在 PATH，git ls-remote 报 Could not resolve host: github.com。未获得可编译的容器全稿，未生成或推送未经验证 PDF/log。I、V 仍纸面归约待独立复核；II、III 未新增局部证明；IV 后续重点为辅助扭曲的整体接口、Ribet 分母与实际 lift 高度。新增文件0。


### v0.280 — 精简版第二十四层：分母行列式与单次提升高度（2026-11-26）

- 上游最新提交仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。基线 v0.279 台账提交 565e4ab。本轮只修改原主稿与本台账；主稿提交 [f143d0b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f143d0bb2b5c17bc322d40ceed0e46b6de49c7e9)、[49648e7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/49648e7481b02fa46f3b92139dc25a511defaf00)，最终 blob 2f8fc70ee2883bde387c174686fff633d97fa897。
- IV：DeterminantBound.lean（686d1d98ab6ce7bb70ff4f087d2a10cbae8b85df）norm_gram_det_le_of_operators。取张成族中的基 ω_k，G_iω_k=λ_ik jω_k，x_b=ΣP_kbω_k；剩余域无限，选共同整点 t_i 使 f_k(t)=Σmιλ_ik t_i 的模达到最大系数模≥exp(−γ)。由 w_ib=Σλ_ikP_kbω_k 的整配对，整矩阵 E diag(f_k(t))ι(P) 行列式模≤1；乘积下界给原 Gram 行列式≤exp(dγ)。不要求 j 单射、x_b 独立，也不逐列分别选系数。
- IV：DenominatorBound.lean（5889d96fe1a6ad7926e0df09a7d183232f91c534）、OnePrimeTie.lean（d161966411413f049b0ae5a6baee8fdd4bcc0a26）、RibetElement.lean（188eeb68d437bfa58bcc30042d4eee66c2111e18）。核对标签投影、有限本征系统筛选、A₀=Πu_x、T=A₀p₀(b)、P=c_lev²T、s=A₀^(|J|+1)f_o；|A₀(π)|≥1 保持 ribet_columns 顶系数 v(C³d)≤r rowBudget，得到局部谱下界。Θ_e 取各处 F_j 或 M_j，核对 step 及边界；F2 递推、实际 tie、Higman 迹整化和 first-order/crystalline-loss 预算仍开放，不宣告 denominatorLe_rowBudget 无条件闭合。
- IV：ComparisonForms.lean（14ef893c54f5db837ea7e4f143b2b1a444b89b5a）exists_comparison_forms。由实际内积恒等式、κϑ≠0 及分离性，γϑ=conj(κ₁/κϑ)、A=u₁* g₁，得到共同 uϑ*gϑ=γϑA 及 A 满射。记录 tableTheta_adjoint_eq_zero、Cartan 整性、比较形式尺度的真实供给；这些深层前件仍待核验。
- IV：LiftVolumeHeight.lean（87938141d4103b485fd5a7125721798f65f973f1）、FitTwists.lean（c62935a73ccbef6c7fc42f45c83f111e811a5825）。压缩 Gram Qϑ=H_j P_L gg*，由 u 单射、A 满射得 qϑ=det Qϑ>0。Fock 整坐标族 λ_a=⟨f_a,g*z⟩ 分离点；选最大赋值行列式的 d 个坐标，Cramer 给对偶基上全坐标整。以 g f_c、g(H_jg*z_b) 为分母配对两族，矩阵恰为 Qϑ 的坐标矩阵，得 |ιqϑ|≤exp(drβ_ℓ)。第一族所有嵌入整，第二族当前嵌入整且 tested，不能混同。依实际 Hecke 伴随及中心投影正交性推出 tested 投影在任意 σ 下收缩。
- IV：无扭曲 Q 的特征向量 z，ζ=g*z，ζ'=conj σ⁻¹ conj σ ζ，σ'=conj σ conj，故 σ'ζ'=σζ；Cauchy–Schwarz 第一变量用 σ'、第二变量用 σ（LevelForms.norm_map_inner_le），不可混同。第二次提交修正初稿该处嵌入。谱估计给 |σq₁|≤exp(2drB₀)。λϑ qϑ=H_j^d|γϑ|^(2d)det(AA*)，所以 λ₁/λϑ=(qϑ/q₁)(Γϑ/Γ₁)^(-d)。q₁ 为全局高度见证，有限素数预算 Σβ_ℓ≤B₀，得比 qϑ/q₁ 高度≤3drB₀。核对 HeckeValueHeight.lean（f61d2e3c521863d4f814e3338e37c4e2c2fd1f84）的逆比高度 10m x^999+k(6B₀−dirCost)，用源尺度比较得到 dk(log b B₀−dirCost)，接回 LongForms.lean（9eff36cf003ac398fbd24361e80e95a03d0b0e05）。实际 Hecke 比值、积分与分母供给依然开放。
- 主稿209550→220008字符，净增10458；41个标签唯一，18处 ref/eqref 目标存在，94对环境正确嵌套。仅为静态检查；容器本轮实际执行 command -v xelatex/latexmk/lean 及 git ls-remote：前两者存在，Lean 不在 PATH，GitHub 域名无法解析。未获得本轮完整 XeLaTeX 编译或内核重放，未推送未验证 PDF/log。I、V 纸面归约待独立复核，II、III 本轮无新增证明；IV 组装及行列式推进而未全闭合。新增文件0。


### v0.281 — 精简版第二十五层：局部一阶变形与多素处顶系数消元（2026-11-26）

- 上游重新查询仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿基线 v0.280，提交 [eaad71f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/eaad71f91c705edbb05f4914b7d31407b58beb24)，blob 4a7f75dffd61c0e4dea041cdd068a5c31908692c。
- IV：AuxPlaceOperators.lean（905dede2e2c55699cc10d9487e02690016ff426a）exists_higman_operator。每个辅助剩余群轨道的代表赋权 c_lev/|稳定子|，其余零，沿群求和等于 c_lev，得到 Σρ(g)^−1 Ψρ(g)=c_lev。稳定子阶整除由源双陪集、剩余约化及嵌入接口提供；不假设群作用自由或 c_lev 可逆。
- IV：OnePrime.lean（fc54b37f5ec16499c9768125c6a8c84c07f2b950）exists_line_stabilizer_log 与 one_prime_first_order。直线稳定子第一坐标取对数 a；转移通过行列式分解，标量 uI 的转移为 [Γ:H]≡n mod ℓ^ν，故 n!·transfer(γ)=n!；不除以 n。选陪集和 T₀、U₀，F=T₀B(−v)U₀，v 为整数代表；Higman 迹及陪集换元给 c₀F(ρ(g)−1)=NZ_g（模 ℓ^ν），LZ_g=0 在原环成立。加权转移及二次函数 f(x)=−v(x)(v(x)+n!) 的差分为 2n!v(x) 模 ℓ^ν，推出 2n! σ(Ft)=2n! σ(Nr)，不在扭商中消去阶乘。
- IV：OnePrimeTie.lean（d161966411413f049b0ae5a6baee8fdd4bcc0a26）exists_tie。实际 Hecke 根串以 P_x(a(φ)^−1 X) 归一；G(X)=((X−q^(t−1))e_j)(a(φ)X)。B(f) 为加权和后作 G(U)，其整算子提升及平凡直线字符级别保持仍消费源接口。L=H(T)·全剩余群和；ChainLemma.lean（bf6e67b89caf07faa6822bb4c74c226a5e31ce5d）正交结论给 LB(1)=0。加权差仅保留 ψ(n!)≠1 的字符，TypeFrobenius 的局部全局输入给惯性迹和 Frobenius 迹的权恒等式；q≡1 mod ℓ^ν 把 q^(t−1) 改成1。实际局部全局证明、根串正交、整算子提升仍开放。
- IV：多处 F2 精确归纳：K=|J|+1，o_j=1，P=c_lev²T；Θ_d 为 F/M/0 的异处乘积。若 K≤|d|+a 且 Θ_o Tz=0，则 P^a Θ_d z=0。a=0 时 d 超过 o；a+1 步 W=P^aΘ_d c_lev，单处 tie 给 W(ρ_j−1)=P^a Θ_(d+1_j) Z_j=0，归纳成立因为 Θ_o T Z_j=0。全群 Higman 迹给 W c_lev=WΨΘ_o，作用 Tz 得所需归纳式。未消去商环零因子。
- IV：RibetFirstOrder.lean（a05cb18d1ee62520f104d41361099db4b23cbe1f）IsRibetElement 顶系数定义与 OnePrimeTie 的实际消费。L(f)=Σ_(d≤o) Θ_d H(f_d) 仅加法映射，逐单项式倍数证明 κL(I)=0，κ=2n!。P^K−D₀^K A₀^K=bv，D₀=p₀(0)c_lev²，ℓ^ν=wκD₀^K，故 wκL(P^K f)=0。循环商 E/e^−1(ℓ^ν e(E))，e(U)=Ul，z=[Ψ]；旧水平 l 固定，T|s 时 Θ_o H(s)z=0 等价于 ℓ^ν Vl=c_lev H(s)y。目标支撑及 f_d|_X=0 (d<o) 使低项经 F2 消失；只余顶项，b|_X=0 把 P^K 换成 D₀^K A₀^K。在原特征零空间消去 ℓ^ν，得到 d_l c_lev H(A₀^K f_o)y=V(d_l l) 整性；目标处 A₀ 的模≥1 保持 Ribet 估值。该抽象消元与 v0.280 的 Gram 估计接通，仍未核验 ribet_columns 的实际晶体损失/预算和局部全局深层供给。
- 本轮仅修改原主稿与本台账，主稿220008→230496字符，净增10488；41标签唯一，18处引用目标存在，95对环境正确嵌套。容器实际检测 xelatex/latexmk 存在、lean 不在 PATH，git ls-remote 无法解析 github.com；连接器能读写源码，但未获得完整可编译本地源文件。没有声称实际编译通过，也未推送未验证 PDF/log。I、V 纸面归约待独立复核；II、III 未新增证明；IV 取得抽象消元推进但尚未整体闭合。新增文件0。


### v0.282 — 精简版第二十六层：晶体缺陷与 Ribet 总预算（2026-11-26）

- 上游仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿在 v0.281 上更新：[987dd0d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/987dd0df81dba62a145f51370a5c8f8eda0506e1)、[d6499a3](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d6499a331c83b2e779eea2a1cc1c5b20a872c951)，最终 blob 23a0f50fee2b735f9a75685a98ef7d868854b6d1。
- IV：BlocksAndCocycles.lean（2bc5a11b2127e4b46eb4f57bfc1bd12f64c1ef55）关系保持 cocycle 经 Artin–Rees 扩张至 B+a^(k+1)M，构造无扭图格子 Y，得到连续性、指定惯性零值及有理 coboundary 的晶体提升；不能断言提升直接属于目标格子。
- IV：RowBalanced.lean（ab1371acacfb1c5f262146456a380a9111ce6444）、CrystallineDuality.lean（85cabaf4fb3b68704ccdc040c34a6b4339ca9cc1）核对局部指数整除、图格子的模配对、非等变线性提升之除以 ℓ^m 的差值、各处关系交的长度次可加性。源局部对偶的开 Sylow/corestriction 具体接口仍待独立复核。
- IV：CrystallineRank.lean（601a4af17cf5f164a2a3b947442192661c680650）区分 cocycle 与 cohomology 秩、归一化长度与 DVR 估值；CrystallineBound.lean（7b7ba1c2ac12f09651b5c1285109ff0435258e79）、OnePlaceDefect.lean（709e688740863f10dbbb284446ca20c0ba2a280a）核对小素数、较大 λ、大素数低 λ 三支及水平素数 tame 支；ExponentTheorems.lean（00f2467f84012fb67b4788ace502a70c5d4eedfc）的实际 cup 指数估计与 Kummer chart 前件未闭合。各块各处的归一化损失合计 ≤2f(r+t/D.t)loss≤4rf·loss。
- IV：RibetElement.lean（188eeb68d437bfa58bcc30042d4eee66c2111e18）核对有限族共同系数环、列迹与扭曲行及 Tate 字符分块、共轭逆同变量迹理想、行块 Selmer 截断、字符块奇部长度、附加惯性多项式、检测集扩充和估值总和。共轭逆迹公式指数为 χ(g)^(t−1)，第二次提交更正符号。源检测界 (|J|+|S|)H≤h₂²²h，扩大 S'≤|S|+2|J|；附加惯性估值≤(2+8f)cr。总预算采取保守系数 r[4+D.t(2+20f+6h₂²²)+h₂²²+h₂]，在 D.t,f≤h₂、h₂≥3 时≤rh₂²⁷；得 vℓ(C³d*)≤r rowBudget 条件式目标。尺度条件、实际局部指数定理、奇部 Sha 及先前 first-order 前件仍需独立核验。
- 主稿 230496→239960 字符，净增9464；41标签唯一、18处引用目标存在、97对环境嵌套检查通过。本轮实际容器检查 xelatex、latexmk 存在，Lean 不在 PATH，git ls-remote 报 GitHub 域名无法解析，/mnt/data 无完整稿件。未完成全文编译、Lean 内核重放或 PDF 推送。I、V 纸面归约待复核；II、III 本轮未扩写；IV 预算组装推进但未无条件闭合。新增文件0。


### v0.283 — 精简版第二十七层：局部 cup 指数的三侧预算与切点（2026-11-26）

- 上游重新查询仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。在 v0.282 主稿上更新 [12fae0f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/12fae0f4519b578811264921bc1d46bc09783c12)，blob def06c4a9bfe8749f59218c42b251ce9c4ebdadb。
- IV：核对 ExponentTheorems.lean（00f2467f84012fb67b4788ace502a70c5d4eedfc）universalSide、mem_cupOrthogonal_of_scaledCupBounds。letterJumps 按系数嵌入的 Teichmuller 值分组，插入0不增加重数；普适侧参数为晶体 cocycle 格子，必须对所有允许的另一侧、配对和模数给 scaled cup 条件。
- IV：FewLowJumps.lean（a86b9c32285a38ddc23f0debec7484c93e21e229）深度提升成本、局部相对长度分三段及全局交。源 relLength_deepConstants_le 仍消费首项空间维数、整组合与零成本提升，未将这些冒充一般过滤模结论。在该前件下，逐字母预算 (2a+1)n_i+3(W+1)r_{σ^-1 i}+6a n_{σ^-1 i}，用交的对角单射及 Frobenius 换元得到 (8a+1)Σn_i+3(W+1)Σr_i≤11Σ((a+1)n_i+(W+1)r_i)。分组嵌入并除以系数域次数，恢复归一化长度≤11f(μ(a+1)+r(W+1))；不假定中间参数子模 O 稳定。
- IV：SparseThickLetters.lean（c7ac57b4aca6855d8ed64542e0b247b221325395）给出独立有限组合证明：禁止三个 thick 字母连续相隔1至J，则从任一字母向后1至2J+1内存在无后续J个 thick 字母的切点。LongGap.lean（a94786663aac435dfc1ec846046c87f00ddad141）最近切点距离 d_-(i)=1+d_+(σ^-1 i)，传播和 φu_I=u_∅。源三侧 25κ+25κ+κ=51κ 预算、sparse-thick 与 two-sizes 取参已记录；具体 Kisin 理想递推、长间隔提升及 IsSafe/ of_isSafe 尚未证明。
- IV：tame_types_exponent 域论构造：f₀=r!、p∤f₀、M=lcm(p^j−1) | p^f₀−1，未分歧域加 p 的 M 次根形成 tame Galois 扩张。M≤p^(r²)，differentExp≤1。第三侧的多项式次数≤N²由伴随矩阵张量与 Cayley–Hamilton，κ=r²(N+1)² 统一支付三侧损失。扩张多项式额外乘 X−1；模 p 根数≤D+1，源 z 下降仅在这些根处分配 p 幂预算，其余单位。末端指数 3(κ+(48(η+W)+4)d)≤3r²(N+1)²+150(η+W+1)。仍消费实际 tilt/Witt chart、z 除性、初始 liftIdeal 与三侧安全性，不能宣告局部 cup 或 C 无条件闭合。
- III：Moments.lean（ec2cb964ede0d5eeae41a077dc6dbfface9c0444）energy_fixingSet_le 实际主/尾能量、陪集幅度有限截断、共同额外水平、finite_sieveSystem、topKernel 与 band_limits 乘积；定位 TopFloor.floorZeroForm_le_main_term 和 FixedLines 的直接依赖。此为缺口定位，未新增 Bessel 积分证明；不重复已重构的平移势函数。II 本轮无新增证明。
- 主稿239960→248549字符，净增8589；41标签唯一、18处引用目标存在、99对环境正确嵌套。实际容器命令确认 xelatex、latexmk 可用，Lean 缺失，/mnt/data 无主稿，git ls-remote 无法解析 github.com。未实际全文编译、Lean 内核重放或生成/推送未经验证的 PDF。仅更新原主稿与台账，新增仓库文件0。I、V 纸面归约仍待独立复核，III、IV 各自深层接口未闭合。


### v0.284 — 精简版第二十八层：Bessel 底层主项与固定向量衰减（2026-11-26）

- 上游最新提交再次确认为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。以 v0.283 为基线，主稿提交 [05864d5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/05864d5d540488d489ba5787d675d3d37b1a3b72)、[cb9f9b1](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cb9f9b11dc7e43df90ca7fcd393210826f258cef)，最终 blob 7494443ad4356ab7d22311e9d2c2a8fe8e643032。
- III：TopFloor.lean（9762970967aef90b3a4e025b7f2891d892c70111），phase 定义、右主同余不变性、有限 Bessel 向量代表无关性、非零内积的共同陪集支持、逐陪集 unipotentMass 内积恒等式及主项严格等式 κ(Z)|_{K_g}=M(Z)^2 M(K_g)。不把 unipotentMass 与 M(K_g) 混同；测度分解、pairingNorm 及 upperPairing 仍消费 StandardLevel 的实际供给。
- III：对 x 不在 K_g，若所有相关 floorValues 体积均大于 ε=min(δ,1/2)，则其中源所给 c∈A×∩R 必在 R×，否则 cR 是非单位集合的子集且指数≥2。经 FlatCharts.hasMatSize_sub_one_of_floorValues 得 x∈K_g 矛盾；因此至少一个小 pivot。LocalTheorem.pivotModulus_sq_le_of_capped 与 TopFloor.lintegral_shells_le 的精确前件、壳层内容理想与预算 T=t+1+n+10^9n^4，保留实际矩阵尺寸、加权平方和、壳层积分、capped 到壳层的尺度转换为未独立证明的必要输入。条件式尾界 M(Z)M(K_g)δ^(t+1)2^(−n)，加主项即 floorZeroForm_le_main_term；不得误称该局部积分已完全闭合。
- III：FixedLines.lean（a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9），非单位并集 δ≤4fb^(−10)≤b^(−9)。固定非零向量的剩余群稳定子指数 q^d−1，d=|BesselIndex|≥k=|κ|，不是固定射影直线或 GL_k；第二次提交更正矩阵秩。源水平外 g^−1 整性、约化满射及主同余逆像条件给 M(Z)/M(K)≤1/(q^k−1)。设 H=10^10n^4，t=k−H，源 pow_chain 给 k≥3H+12，9(t+1)≥6k+45；b^(6k)M(Z)/M(K)≤2b^(−4k)≤1/2，且 b^(6k)δ^(t+1)2^(−n)/M(K)≤1/2。故 κ(Z)M(K)b^(6k)≤κ(K)M(Z)。各选定处及其共轭分组，群及相位乘积，Haar 比例 a 使 κ 按 a³、M 按 a 缩放，两边 a⁴ 消去，得到 b^(6k|Σ|) 因子。仍消费底层积分及 box 测度输入；Moments 的 top kernel 频率界、finite sieve、packet/mass 与完整能量常数未闭合。
- IV：修正 v0.279 平凡化 cocycle 的限制—余限制错误。DiscreteUnits.trivialisedCocycles.corestrict_mem 给 cor res(f,z)=(ef+a,ez+(g−1)a)，a=Σ_s z(s)，非直接 e 倍。系数满射提升 a，减常值平凡化对后乘 e^−1；I 在 U 中作用平凡使常值对合法。限制单射因 f 保留在整个非空 X，z 由 f 唯一确定。与 GreenbergWilesBound 末端 sub_mem/coboundary 对应。
- 主稿248549→256883字符，净增8334；41个标签唯一、18处引用存在、100对环境正确嵌套。实际容器命令：xelatex、latexmk 存在，Lean 不在 PATH，/mnt/data 无主稿，git ls-remote 报 Could not resolve host: github.com。未实际全文编译、Lean 内核重放或推送未经验证的 PDF。仅改现有主稿与台账，新增仓库文件0。I、V 纸面归约待独立复核；II 未新增证明；III 的底层主项与固定向量衰减推进，IV 纠正旧错误，尚无五板块整体闭合。


### v0.285 — 精简版第二十九层：有限频率界与顶层筛法的接口（2026-11-26）

- 上游最新提交再次确认为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。在 v0.284 基线上更新主稿 [c303801](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c30380101f9edc25fb8fd2057a89ac4a7b1d0be5)，blob cca33cd85029ae5d12a851b37db4715a3662febc。
- III：TopFloor.lean（9762970967aef90b3a4e025b7f2891d892c70111）enorm_floorForm_le；有限半局部 I(ξ)=Πq_v^{v(ξ_v)} 可小于1，D(ξ)=Πq_v^{max(0,−v(ξ_v))}≥1。finHeadWeight 是部分乘积 P_l 的权。核对两类权函数（字符及相邻头差），逐分量选择 η、w，使 η−ξ∈βR、ξw∈R、md(w)≤D(ξ)^−1；壳层 t+12 与六次分母体积预算，仍消费 actual gauge minor、formModulus、data_mem 和壳层定理，未宣称这些输入独立成立。
- III：GlobalSieve.lean（0ad01a3eec4c5dcd2a51bb1d9773f7834970e372）实际 frequencyGain=√I(ξ)^(k−n^7)D(ξ)^−6 b^(n^9 f)。取 K=n^6，t=k−n^7；pow_chain 保证前件，md(g)^−1≤g₀^(2f)，g₀≤b^23，(2/md(g))^(n^6)≤b^((46f+1)n^6)≤b^(n^9 f)。该指数吸收已给纸面推导。不把展开版较弱三次分母包络误作精简版六次。
- III：FiniteSystem.lean（1c169e04852f767f1d1a0140448d902c16dd04e7）、EichlerFlag.lean（3da2606a049a092719b779802cb8ead3af7141ce）顶层紧开平均：K_L(u)=∫1_L(c(l)−u)F(l)dσ，Tonelli 得绝对可积；Fubini 后 ∫ψ(ξx)K_L(unitOrOne x)dx/|L|=m_L(ξ)∫ψ(ξc(l))F(l)dσ，m_L 为紧开 L 上字符平均，零频率1、非平凡限制0。消费源 top unfolding 的可积性，不用点值密度极限。记录 SieveSystem 的逐层递推、同末坐标半正定、连续性及非对角条件，仍待局部供给。
- III：**空集边界审计（开放）**。v0.284 底层多处衰减与源 groupMeasure_boxSet_le 仅直接导出 |J₀|≤(1+b^−6)b^(−6k|Σ|)。精简版实际声明为 ((1+b^−6)/b^(6k))^|Σ|；非空 Σ 可由前界推出，Σ=∅ 时不能直接推出1。旧展开版 FiniteSieveSystem.lean（c297003676ed56e6519f9716694160c68ffc79c3）亦写同一幂，而 massIntegral_full_le 给 1+b^−6。须核对源额外前件、证明空集锐界，或以外乘常数重新核算 Moments。仅记录现有纸面推导不足，不声称已找到 Lean 定理反例；未内核重放。
- III：有限半局部 step function 的紧开轨道并集取有限最大值；给出紧支撑、局部常值、H 不变和下界的证明。siegel_sum_le_lintegral_quadric 的 classSum_norm_eq（OneVector）需秩≥3、正性、局部常值、紧支撑和水平不变；codifferent Fourier 截断、mass_near_quadric_off_places_le 与 packet 索引单射仍开放。II、IV 本轮无新增证明。
- 主稿256883→264751字符，净增7868；41标签唯一、18处引用存在、102对环境正确嵌套。实际检测 xelatex/latexmk 可用、lean 不在 PATH、/mnt/data 无完整主稿、git ls-remote 无法解析 github.com；未完成全文 XeLaTeX、Lean 内核重放或推送未经验证的编译产物。仅更新原主稿和本台账，新增文件0。五板块仍未整体闭合。


### v0.286 — 精简版第三十层：相干包的不重计数与能量尾项（2026-11-26）

- 上游最新提交确认为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿在 v0.285 上更新 [0f4cc38](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/0f4cc384a189a1a0e98623e2ff7027e17e475923)，blob ddd7ef217384b8664461704017744f78c1c3d7eb。
- **撤回 v0.285 空集疑点**：精简版 FiniteSystem.lean（1c169e04852f767f1d1a0140448d902c16dd04e7）实际文本为 ((1 + S.b⁻¹ ^ 6) / (S.b ^ (6 * 𝔰.k)) ^ #Sg)，指数只作用于分母；正确底层参数为 (1+b^−6)b^(−6k|Σ|)，空集时为 1+b^−6。旧展开版也同此括号。此前误读系中文重构错误，不是上游漏洞；原主稿直接纠正，本历史记录保留并在此撤回。已有底层条件式估计与源参数一致。
- III：GlobalToLocal.lean（6b717f446ef9a78dc4ae91400a2394bba8d91610）termPosition_floorGroup_spec、exists_hasSum_cosetAmplitude，核对末轨道坐标、N·ω*ω=t*t−N²、Weyl 运输；big_cell_unique 的单射与绝对和支配的逐项极限。FiniteSystem.sum_blocks_le_topKernel 按 (c,ω) 分组、共同 t，l_i=L_i,T^−1，A_i(a) 为 k_i,T^−1 a 所属有限陪集。若 l_i l_j^−1∈K_g 且 (a,A_i(a))=(b,A_j(b))，则 a=b，reduction_eq_iff 给同余约化相同，末轨道相同与全局 principalLevel 识别给 c'_i=c'_j 且 σ_i^−1σ_j∈P∩U={1}，四元组单射给 i=j。仍消费源类代表唯一性、局部全局识别及轨道邻域供给。
- III：correlation_smul_eq_cosetAmplitude 实际复标量乘无限处向量等式；有理幺幂截止函数 partition of unity、两侧相位及绝对可积性接口；共同 Gram 二次型每包为 G_t M(K_g)^2 y_i。每块恰 |C| 个包，能量局部下界乘 M_H(K_g)；以同一 D₀ 满足 massRatio≤M_H(K_g)M(K_g)^2|C|D₀、packetConst=D₀·#Classes·siegelConst，Siegel 权取 G_t massRatio Σ y_i/D₀，消去 G_t 得块能量上界 (1+b^−6)packetConst·Re Q/(|L|massRatio)。实际 D₀ 测度界、共同 Gram、局部轨道邻域及 Siegel 质量仍待验收，不宣告相干包定理整体闭合。
- III：CrudeEnergy.lean（da67bf862a4c5e72ab6a81a7dfb462545cd8833f）、Moments.lean（ec2cb964ede0d5eeae41a077dc6dbfface9c0444）精确尾项量词。s=|Σ|≤f，y=b^(−6ks)，C=yD，w=(1+b^−4)yD；τ^44 D₁≤D、τ^4=b^(kf) 给 τ^20D₁≤C。R_link={Λ:Σ≠univ}，仅 Σ=univ 才丢弃 link，此时 X=q₀^f≥b^(10f)，τ^12/X^k≤b^(−7kf)≤y。不得对任意小 s 声称此界。x=b^−4，最终差 (1−x)(1+9x)−[(1+x)^3+x^3]=5x−12x²−2x³≥0。已补齐前稿相干主项归一化的尾项条件与末端数值消去；实际粗能量、局部 sieve 与 Siegel 输入开放。
- 主稿264751→270963字符，净增6212；41标签唯一、18处交叉引用目标存在、102对环境正确嵌套。实测容器 xelatex、latexmk 存在、lean 不在 PATH、/mnt/data 无稿件，git ls-remote 报 Could not resolve host: github.com。未执行全文 XeLaTeX 或 Lean 内核重放；未推送未经验证的 PDF。仅修改原主稿与台账，新增仓库文件0。I、V 纸面归约待独立复核；II、IV 本轮未新增证明；III 撤回误读并推进必要包计数和尾项，不宣告五板块全部闭合。


### v0.287 — 精简版第三十一层：Siegel 单向量公式与有限处质量（2026-11-26）

- 上游最新提交再次确认为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿在 v0.286 上更新 [63f7f44](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/63f7f44c03afa3d5bf9df9aab1def7443e3f6cfe)、[8479310](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8479310a544a4b8a8b0356132c733ff290b217a6)，最终 blob 3d7f9f54d0da1132ef44b51d4214ee29ff718e9b。
- III：SiegelWeilFormula.lean（4277ff0a84d10e7e1f73516d9ff76505072899ea）及 OneVector.lean（d9f90a7b5170a98542f261fa08b05aee695a6bff）。引用源标明的 Weil, Acta Math.113 (1965), n.52 Thm.5 收敛域公式，p=1、k≥3；没有重复一般证明，也未声称已核对原论文原页。展开单向量 shear、加法正交和高斯 Fourier 反演；实际 mixed model 实现、基本域与测度归一化待验收。
- III：FinitePlaceDensity.lean（d53185b90cb994c0af5ed56e7cf23aba91230271）enorm_integral_codifferent。C_M={z=z̄:Mz∈d^−1}，m=M^−1；必要性以 z=m(a+ā)，充分性以源整 trace-one adele τ，半迹恒等式给 annihilator 为 my∈Ô。有限正测度下 Fubini 及紧群字符积分给精确非负 Fourier 截断等式；不是形式 delta 运算。
- III：TorusMajorant.lean（9228ab231ce49ed76c8548f2f06c74138e638b15）lintegral_gauss_sum_le_idealZeta。导子 I_b={r:∀s∈Ô,ψ_f(brs)=1}，平方范数按差 u 展开、内层积分消去非 I_b^k，得 |G|²≤V^(2k)[Ô:I_b]^−k。每个 conductor 的 b 可由至多 [Ô:I] 个体积1的 C₁ 陪集覆盖，k≥2(μ+1) 给积分≤ζ_Ô(μ)V^k。有限指数理想通过模整数有限商与非零整理想对应。Euler 乘积在绝对收敛域给 ζ_Ô(μ)≤ζ(μ)^d，log ζ(μ)≤2^(1−μ) (μ≥3)；a d≤2^v、μ=u+v+4 给 ζ_Ô(μ)^a≤1+2^−u。实际 a=u=n，v=2ϱ，μ=3n+2；k≥2000n 支付 Gauss 条件。未使用 GRH。
- III：mass_near_quadric_off_places_le。水平外整及二次条件定义 G，投影至 T 的限制 Haar 为 v₀ 倍局部 Haar，v₀=vol(G∩ev_T^−1(R_T^k))有限且可为0；任意局部偏移及测试函数共用 v₀。S_m={Γ skew:m_T δ^−1 Γ∈R_T}，α_Γ=β−iota_T(δ^−1Γ+β_T)。x_T 整时 Γ 的允许集合为 S_m 的平移且在 R_T 内（M整及δ、δ^−1整）。Tonelli、逆不同截断及 Gauss 界给 vol(C_M)ν_T(S_m)v₀≤ζ_Ô(μ)V^k，保留 skew 测度因子。
- III：StandardLevel.lean（ec149f4a38c54931f75c7e106ce94d1d6e65c5a4）eventually_mass_near_quadric_le 的 disintegration 连续性及 middleBaseChange 行列式仍为明确前件。FiniteSystem.siegel_sum_le_lintegral_quadric 中严格余量 r*=(1+b^−6)/(1+2^−n)>1 支付 Fourier 截断与局部邻域逼近；取所有 c>曲面积分的下确界。LatticeChart.classSum_eq_sum 消费 aut_columnLevel 稳定子为1；ππ̄=N、T外 N 为单位及共轭稳定给 md(π)=N^−f；α_v=(|t|²−N²)/N，直接得到 siegelConst=(π_circ^k/((k−1)!N^k))^f |D_E|^(1/4)V^k。完成有限 Fourier 核心、zeta 与末端常数；局部 disintegration、Weil 实现及基本域测度仍未独立闭合。
- 主稿270963→282315字符，净增11352；41标签唯一、18处引用目标存在、104对环境正确嵌套。实际容器命令确认 xelatex、latexmk 可用，lean 不在 PATH，/mnt/data 无稿件，git ls-remote 报 Could not resolve host: github.com。未实际全文编译、Lean 内核重放或推送未经验证的 PDF。仅更新原主稿与台账，新增仓库文件0。I、V 纸面归约待独立复核；II、IV 本轮无新增证明；III 深层前件仍开放，不能宣称五板块整体闭合。


### v0.288 — 精简版第三十二层：短列张成与 seesaw 有限截断的整性（2026-11-26）

- 上游最新提交重新核对仍为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)，以 v0.287 为基线。主稿提交 [bdea55d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/bdea55d3d387c94db6328dcf4f11b77676d1647f)，blob b2f636a6d343c19fbeed9035a24b034325e0a397。
- II：ChainValuation.lean（19e853dfa8c645bfcdf3b3e21183f9b432620ef7）。剩余单位生成元提升至 norm-one adele，中心差分的固定空间经自由水平类数指数控制；N−1 整除水平扩张指数，dim ker(1−Z_w)≤d/(N−1)。rank-nullity 逐因子给 dim T_S^−1(F)≤dim F+|S|d/(N−1)。Weyl 格子在整紧群平移下稳定，平方范数损失 4^|S|；同一 B-short 张成族取中心差分像，保留所有 p-adic 与复嵌入量词。短基的不同理想参数 N_d 与水平素数 N 分开，Y_c 是短的独立格子列而非酉基；根单位数组的多项式分离及自由水平 deltaForm 无平均分母已展开。实际短格子基存在、Schur/Weyl 格子与 R^(6M) 范数估计仍待独立验收。
- II：IntegralAsCosetSum.lean（32fb5c67023696c8e6be524aa445e0c7804529d7）exists_cut_coverMultiplicity_dvd 的群论证明。紧 D₀ 在 G/J 的像有限，每 S 轨道取一代表 C，H=S∩A，T=HC；对 t=xJ，L=S∩xJx^−1，m_T(t)=[L:L∩H]。取正规核 L₀，假设 (xux^−1)^(q^j)∈A 对全部 u∈J，推出 L/L₀ 每元阶整除 q^j；Cauchy 定理使群阶所有素因子整除 q，故 m_T|q^h。q 可合数或1，不误假 L∩H 正规；q=1 重数1。H 的 Haar 体积1时，1_T/m_T 沿 S 平移的积分在覆盖支撑为1。纤维周期的 [K_f:J] 与有限陪集体积抵消，给共同 κ·Σ b(t)/m_T(t)；实际 proper cutoff 与 quotient-measure stages 仍消费源输入。
- II：SeesawTheorem.lean（0e6f5541f15ddb75c30751d22163bfdbd4194d91）核对 exists_stage_cut：第0层用 chosenLevel；正层用 K_f 与扭曲处 adapted-basis 对数差 [-k,k] 的有限类型；真正的 near-lines、局部同余幂及支持仍待核验。逐层以 S_k(y)=Σ m_T(t)^−1 S(y[k←t]) 更新有限组合，q 外整性保持；空扭曲 q=1 时重数1，源 principalLevel 指数界给 cutBound^k，尚需核对精确秩预算。列水平动作通过 T 的稳定性和重数不变性换元。
- II：AdmissibleComb.lean（6519d031bf78b2243efbb71d09f47e500c1bf32c）。合成系数 h_j=Σ c_i e_ij，dd'h_j 整、各复共轭 l¹ 范数≤BB'；有限阶因子不增预算。normUnit_smul 在 aC≠0 时选 d/(aC) 将共同 d 清除，在 aC=0 时取单位1且为零组合。seesaw 先选不随扭曲变化的常数，后选 Ψ，对所有 φ 统一；theta 单步交换、reducedVacuum、exists_isGoodDatum_of_invariant、N 处 paired chain 及局部 raising 仍为实际开放前件。
- 主稿282315→291040字符，净增8725；41标签唯一、18处交叉引用目标存在、104对环境正确嵌套。实际本轮容器检查：/usr/bin/xelatex、/usr/bin/latexmk 存在，lean 不在 PATH，/mnt/data 无完整稿件，git ls-remote 返回 Could not resolve host: github.com。没有实际全文编译、Lean 内核重放或推送未经验证的 PDF。仅更新原主稿与本台账，新增仓库文件0。II 群论、系数代数及短列中心差分推进；III、IV 本轮未新增证明；I、V 仍待独立复核。未宣告五板块整体闭合。


### v0.289 — 精简版第三十三层：水平素数的成对 Fourier 算子与公共整模（2026-11-26）

- 上游最新提交重新核对为 [72fead1](https://github.com/lsernau/grh-lean/commit/72fead102f663d5c7a407964a13dc0cf9d977207)。主稿从 v0.288 更新 [fa49877](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fa49877fec8b3b7bb6b5aa1738ba93cb51c43d01)，blob f070f702c7b0cc76e73fda49f0c5c7e26e0c9c6c。
- II：NamesAtSplitLevel.lean（f404d684189e658efb32374c500cd05900e12ba7）核对两套分裂处 P,S 同共轭闭包，R/NR=ΠF_N。Nz 整时剩余 y 唯一；否则所有项为零，不声称候选唯一。p=1+(N−1)ε、p'=N+1−p 在 P∩S、P\S 的两种缩放；逐坐标用同一个 y 配对末列末行，真实 Schrödinger 相位与 name 实现待核验。
- II：对末坐标为单位的 y，C 为换末列的单位矩阵，k_y=y_last^−1 CC^T 可逆且末行末列均为 y；局部 GL 提升。u=diag(1,…,1,N^−1) 的矩阵块直接计算给 lastRowDatum_conj_u0。LiftLaw 的整双侧等变性、分歧中心差分消去某分量末坐标为零的项，得到 F_(j+1) B_j φ=γ_j B_j F_j φ（条件于实际 LiftLaw）。成对非零向量数 o_i=Π_w(N^r_i−1) 为 N-adic 单位，完整累积标量 Π_(i<q)(d_i o_i Π_(l<2i+2)γ_l)，早期 γ_l 重复出现；不以该单位计数推断实际行列式字符为单位。
- II：LiftCharacters.lean（db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45）exists_indexDvd_fourierOp_pow。自由水平求值坐标的 tableau 总权 T_a 通过置换矩阵共轭及 det 得各坐标相等，Σ T_a≤dfa，T_last≤dfa/r。移动整模的对角算子行列式 N^T_last；沿实际求值 comap，先 B=S 后逐次 B=P，公共指数 N^((ϱ+2)T_last)；源尺度给 e_N≤4mfb·dim(C)。源 IndexDvd 为有限生成整模指数见证，不以非离散估值环商基数代替。实际有理整代表、mirabolic 水平识别及 F 保持列空间仍为前件。
- II：ConjugatesOfJets.lean（8b841d76bb938d8a18fd4341aa832a20b13dd9e0）raises 的全 g,h,ξ 量词、非 Archimedean 加法及标量规则，标准数据 raising 因子 (‖ι(c)‖/‖ι(δ̄ P.d)‖)^L；消费实际 theta jet 整性。TwistedHeckeType.lean（ccae44b8b21d1bface80bc3c8b10370a48c8ea48）name_lastColDatum_mem_raises 的二次子域 δ 选择及 N^fb 每层预算，chain₂_pairTranslates_eq_smul_chain 的共同 N^2mfb 标量，joint invariant 合成与 restrictToY_of_diag 给 gauge≤N^3mfb。LocalStatement.lean（9d5bd0d698b0db2850cbd306d8d400d7e99a3547）p=N 分支以同一整子模覆盖所有 good data；源 allowedLoss ceiling 前件仍需核对。未独立验证实际 Weil 名字变换、行列式字符估值、标准 jet 整性或 mirabolic 水平识别。
- 主稿291040→299644字符，净增8604；41标签唯一、18处引用目标存在、107对环境正确嵌套。本轮实测 xelatex、latexmk 存在，Lean 不在 PATH，/mnt/data 无完整稿件，git ls-remote 报 Could not resolve host: github.com。未实际全文编译、Lean 内核重放或推送未经验证的 PDF。仅修改既有主稿与台账，新增仓库文件0。I、V 纸面归约待独立复核；II 水平素数子链推进，III、IV 本轮无新增证明；五板块尚未整体闭合。
