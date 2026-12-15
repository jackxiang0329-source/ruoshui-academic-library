# 1973年陈氏定理：讲义与第三方 Lean 声明对照

第二十七批。外部对象：[lixiang90/chen_theorem](https://github.com/lixiang90/chen_theorem)。以实际源码、稳定声明名和行号登记，按定义、目标、弱式、相关接口、范围差异及未定位分级。以下不是内核验证，也不认定所有陈述等价。

## 版本与证据

- `formal/lean-toolchain` 指定 `leanprover/lean4:v4.32.2`（blob `0ec5999cc044e45c8e7c613fc6830e018b47d595`）。
- `formal/lake-manifest.json`（blob `69185d2b947aa9a6630fd2342cd1888eeedcb483`）中 Mathlib 提交 `905b95818eb32af7874a58b427f50c1711a5e96c`。
- `formal/Audit.lean`（blob `c2e7b5e0a43bf7d542de0851349504cfae69e48b`）调用 `Lean.collectAxioms`，白名单为 `propext`、`Classical.choice`、`Quot.sound`。此处只核对源码，不把外部报告当作独立执行结果。
- 第二十八批已固定外部完整提交 `11dcca8fc3ab340358503278c46d72aef072a6e7`，并按该提交重新读取18个关键文件，全部指纹一致。详见 `lean-lock.json`。尚未下载整个仓库或实际运行构建与依赖检查。

## 30项对照

| 讲义标签 | 源文件代号 | 声明及行号 | 关系 | 范围与限制 |
|---|---|---|---|---|
| `ch:scope` | Defs | `IsP2`（38行）；`chenCount`（43行） | 定义对应 | 允许两个素因子相等；p=x 时差为0不属于P₂。 |
| `lem:constant` | Defs | `twinConst`（52行）；`chenConst`（57行） | 归一化 | Lean chenConst x 对应讲义 D_x，不是讲义 C_x；C_x=2e^(−γ)D_x。 |
| `lem:gamma` | Defs | `chenPhi`（66行） | 定义/桥接 | Lean 取不完全Gamma积分为定义，不能以此替代轮廓反演证明。 |
| `lem:gammatail` | Sieve | `chenPhi_eq_zero`（91行）；`chenPhi_nonneg`（104行）；`chenPhi_le_one`（118行）；`chenPhi_monotoneOn`（140行）；`chenPhi_ge`（303行） | 同型定理 | 尾界 log x≥10⁴，y≥exp(2(log x)^−0.1)。 |
| `prop:largesieve` | Sieve | `large_sieve`（417行） | 同型/范围 | Lean 此声明用实系数；第14章已通过原特征集合共轭对称性证明复系数桥梁，常数X²+πN不变。 |
| `prop:dyadic` | Sieve | `large_sieve_dyadic`（426行） | 弱式对应 | Lean 存在绝对常数，未定位讲义显式系数8与2π。 |
| `prop:fullmoment` | Fourth | `lFunction_fourth_moment_with_height_log`（370行） | 同型/常数 | 保留高度对数，模数≥2，Re(s)≥1/2；存在常数，不直接认证110000。 |
| `lem:primitive` | Sieve | `primitive_char_sum_bound`（817行） | 范围差异 | 奇平方自由模数，m为自然数且m≠1；第14章以m=r+2k的同余代表证明任意整数自变量桥梁，模数限制保留。 |
| `lem:primitivegeneral` | Sieve | `primitive_char_sum_bound`（817行） | 独立扩展 | 此声明不覆盖任意模数，未定位讲义素数幂扩展。 |
| `lem:lambdaunit` | L5 | `abs_sieveWeight_le_one`（375行）；`sieveWeight_support_squarefree`（160行） | 接口对应 | 在共同参数与支集下比较。 |
| `lem:lcmweight` | L5 | `abs_sieveLcmCoeff_le`（1624行）；`sieveLcmCoeff_eq_zero_of_not_squarefree`（1640行） | 接口对应 | 平方自由支集及3^ω(d)界，须对齐筛水平。 |
| `prop:m3` | L5 | `abs_mThree_power_bound`（4359行） | 相关估计 | 非既约余项的误差指数并非逐项等价。 |
| `prop:m5` | L5 | `mFive_le_arithmeticMajorant`（3688行） | 相关估计 | Euler修正，讲义精化误差尚无同一声明。 |
| `prop:boundary` | Est | `smoothingBoundaryMass_le`（75行）；`sieveMSmoothingError_le`（110行） | 相关估计 | 需对齐平滑边界归一化和余项。 |
| `prop:lemma5close` | Est | `sieveOmega_le_mOne_add_mTwo`（198行） | 相关估计 | mTwo与讲义有符号总余项的精确桥接未建立。 |
| `prop:m2close` | L6 | `lemma6_deriv_fourth_moment`（32行）；`mTwo_le_log12`（6244行）；`mTwo_le`（6274行） | 相关估计 | Lean 0<ε<1/100、log^12强界及2.01弱界；讲义log^13、ε<1/10及SW路线非同一证明。 |
| `prop:lemma7` | Est | `mOne_le`（288行） | 同型/范围 | 系数8+24ε一致；Lean ε<1/100，讲义ε<1/10。 |
| `lem:integral24` | Num | `equation24Integral`（44行）；`equation24_integral_bound`（223行） | 同积分/数值 | Lean 上界0.49254，不认证更精细的讲义上下界。 |
| `prop:lemma8` | Est | `sieveOmega_le`（476行） | 定量目标 | 3.9404，chenConst对应D_x；须对齐候选。 |
| `lem:cert27` | Num | `equation27Integral`（435行）；`equation27_integral_bound`（753行） | 相关积分 | Lean 下界−0.0164725，非讲义定点整数证书。 |
| `prop:lemma9` | Est | `sieved_lower_bound`（618行） | 定量目标 | 2.6408，须对齐筛端点与候选限制。 |
| `lem:bvinterface` | BV | `bombieriVinogradov`（251行） | 外引接口 | 已存在Statement声明，尚未逐项审查全部实现。 |
| `prop:weightedprofile` | RB | `richert_bombieri_equation26`（105行）；`eventually_richert_bombieri_equation26`（132行） | 相关接口 | 原式(26)与现代线性筛输入并不自动等价。 |
| `prop:weight` | Main | `key_inequality`（26行） | 组合目标 | Lean 汇合Ω及x^0.91，讲义先扣Q、E，有限不等式不逐字等同。 |
| `prop:chenfinal` | Main | `chenCount_lower`（109行）；`chen_theorem`（142行） | 最终目标 | 0.67及存在性一致，充分大用atTop表达。 |
| `prop:1973extra` | Main | `chenCount_lower`（109行） | 非等价强化 | 0.67不能推出0.676。 |
| `prop:shiftfinal` | Main | `chenCountShift_lower`（175行）；`chen_twin`（246行） | 范围差异 | Lean h为自然数且正偶，负移位未定位；自然数截断推广到实截断仅凭渐近等价可保留任意小于0.67的系数，不能自动保留0.67。 |
| `prop:half832` | - | — | 未定位 | 后续1978及2004半水平路线不在已核声明中。 |
| `prop:mix835review` | - | — | 未定位 | Fouvry与Iwaniec型混合路线未找到对应声明。 |
| `prop:wu836cited` | - | — | 未定位 | 吴杰中间估计引用版不在已核声明中。 |

## 来源文件内容对象

| 代号 | 外部路径 | Git blob |
|---|---|---|
| Defs | `formal/ChenTheorem/Defs.lean` | `afcb0d78941ab62b89cfe099d5931b8f1471b9b6` |
| Sieve | `formal/ChenTheorem/SieveLemmas.lean` | `a457ed0cd629d8a0c51fdcb65b34fd60a0bb2e60` |
| Fourth | `formal/ChenTheorem/Lemma3/FourthMoment.lean` | `700ab5f2593430bc3e9c039a4822232db0fa7c13` |
| L5 | `formal/ChenTheorem/Lemma5/Core.lean` | `0520af54af864a2da45c0767ff2f61f293a5ee60` |
| L6 | `formal/ChenTheorem/Lemma6/Core.lean` | `12de8b4f77b6bcc5a313c591fe8178474008e7a6` |
| Est | `formal/ChenTheorem/MainEstimates.lean` | `85217548321be93b9d32cf5f2483a872717bd3e4` |
| Num | `formal/ChenTheorem/Main/NumericalBounds.lean` | `a9b6788b3c2978ad7e09499670125a53841bec58` |
| Main | `formal/ChenTheorem/Main.lean` | `1db2bf3f78910aeae3b866ed7a069151d984e5d5` |
| RB | `formal/ChenTheorem/Lemma9/RichertBombieri.lean` | `224621452549a17e79b250eb12c65489b8ccb2b2` |
| BV | `formal/ChenTheorem/Lemma9/BombieriVinogradov/FinalEstimate.lean` | `4c2087c621a70bab7876e39276468199ee12b533` |

## 内核复验边界

需固定外部完整提交和依赖，实际运行 `lake build`、`lake env lean AuditAnalysis.lean`、`lake env lean AuditSieve.lean`、`lake env lean Audit.lean`、`lake env lean AuditAll.lean`，保留退出码及日志，再逐项桥接定义和量词。当前本地无Lean且github.com DNS失败，命令未实际执行。0.676、负移位、任意模数扩展及1978年后的路线，不得由上述已核声明推断已形式化。

## 第二十八批桥梁复核

固定完整外部提交后重新核对18个文件。讲义第14章新增两个传统数学桥梁：实系数到复系数的大筛常数保持；奇平方自由模数下自然数自变量到任意整数自变量（含1和负数）。二者尚未转为经过Lean内核检查的桥接声明。固定正偶移位自然数截断到实截断的精确系数限制已注明。独立复验前使用 `verify_lean_snapshot.py` 核对固定版本；此脚本仅预检，不运行外部代码。
