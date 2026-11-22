# Raffoul第22轮：全部36份已登记数学回归脚本实际GitHub回读台账

日期：2026-11-22。**本轮真实从GitHub分三批读取了严格工作流里注册的所有36个test_raffoul_*.py路径的文件内容**，按四空格缩进的Python `def test_...`声明直接逐份计数，批次小计是 **312、222、323**，总体**857个方法定义**。36个路径均存在且在工作流中各有3次引用（push过滤、pull_request过滤和unittest执行命令）。这个可重复的脚本清单是有证据的源码登记计数，**不是实际GitHub Runner的857项测试全通过**。

| 序号 | 脚本 | 实读定义数 |
|---:|---|---:|
| 1 | `scripts/test_raffoul_math_qa.py` | 55 |
| 2 | `scripts/test_raffoul_ch1_ch2.py` | 32 |
| 3 | `scripts/test_raffoul_ch2_mid.py` | 31 |
| 4 | `scripts/test_raffoul_ch3_ch4.py` | 30 |
| 5 | `scripts/test_raffoul_ch5_strict_qa.py` | 25 |
| 6 | `scripts/test_raffoul_ch5_floquet_qa.py` | 22 |
| 7 | `scripts/test_raffoul_ch6_round6.py` | 31 |
| 8 | `scripts/test_raffoul_ch7_round6.py` | 9 |
| 9 | `scripts/test_raffoul_round7_neutral.py` | 13 |
| 10 | `scripts/test_raffoul_round7_variable_delay.py` | 9 |
| 11 | `scripts/test_raffoul_ch4_round8.py` | 19 |
| 12 | `scripts/test_raffoul_ch3_round8.py` | 36 |
| 13 | `scripts/test_raffoul_figures_round9.py` | 16 |
| 14 | `scripts/test_raffoul_phase_figures_round9.py` | 13 |
| 15 | `scripts/test_raffoul_round10_source_borders.py` | 14 |
| 16 | `scripts/test_raffoul_round11_fig56_source_fidelity.py` | 16 |
| 17 | `scripts/test_raffoul_round11_ch3_originals.py` | 10 |
| 18 | `scripts/test_raffoul_round12_equilibria_jordan.py` | 22 |
| 19 | `scripts/test_raffoul_round12_fig55_fig56_source_alignment.py` | 14 |
| 20 | `scripts/test_raffoul_round13_saddle_source.py` | 22 |
| 21 | `scripts/test_raffoul_round13_jordan_original.py` | 26 |
| 22 | `scripts/test_raffoul_round14_linearization.py` | 30 |
| 23 | `scripts/test_raffoul_round14_example517.py` | 12 |
| 24 | `scripts/test_raffoul_round15_equilibria_floquet.py` | 27 |
| 25 | `scripts/test_raffoul_round16_lyapunov_audit.py` | 30 |
| 26 | `scripts/test_raffoul_round16_periodic_example72.py` | 18 |
| 27 | `scripts/test_raffoul_round17_volterra_criteria.py` | 30 |
| 28 | `scripts/test_raffoul_round17_variable_delay.py` | 28 |
| 29 | `scripts/test_raffoul_round18_volterra_history.py` | 22 |
| 30 | `scripts/test_raffoul_round18_nonlinear_neutral.py` | 20 |
| 31 | `scripts/test_raffoul_round19_large_contraction_counterexample.py` | 25 |
| 32 | `scripts/test_raffoul_round19_periodic_zero_coefficients.py` | 24 |
| 33 | `scripts/test_raffoul_round20_example619_instability.py` | 32 |
| 34 | `scripts/test_raffoul_round20_large_contraction_domain.py` | 24 |
| 35 | `scripts/test_raffoul_round21_periodic_auxiliary_sharp.py` | 42 |
| 36 | `scripts/test_raffoul_round22_neutral_history_domain.py` | 28 |
| **合计** | **36份** | **857** |

**新增部分：** 第21轮35脚本/829定义，本轮加scripts/test_raffoul_round22_neutral_history_domain.py的28定义=36脚本/857定义；不重复计算已有源原编号数学题。工程辅助脚本scripts/audit_raffoul_test_inventory.py并非unittest数学脚本，也不计入36。严格Actions门槛更新为36脚本/857方法定义，真实push-run日志当前仍未成功读取或核实，不能声明Q6已验收。

**第二本独立：** Kelley–Peterson第二版15个ElegantBook结构方法＋本轮20个权威来源/错书防混淆方法＝35个非数学方法定义，不能混入Raffoul的857项，也不能称其Q2已校35题；本书可信同版Q1原数学正文0页、Q2数学原题0题、Q3原图0。

**完整审查标准：** Q1英文同版数学原页准确翻译、Q2数学证明与反例、Q3原图校对、Q4术语/语言、Q5编译与PDF逐页视觉、Q6实际Runner成功属于独立指标。定义数量或AST静态检验不能替代其余维度。
