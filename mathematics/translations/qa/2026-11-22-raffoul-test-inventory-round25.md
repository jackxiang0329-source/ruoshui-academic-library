# 第25轮：Raffoul数学回归脚本完整台账（与来源Q0审计严格分账）

日期：2026-11-22。上一轮已**逐文件从GitHub读取38份数学测试脚本**，有971个unittest方法定义；本轮新增已回读的test_raffoul_round25_example617_optimal_ball.py **38个数学测试方法定义**，共**39份脚本、1009个定义**。所有新脚本在严格Actions的两处路径过滤和unittest命令各出现一次，AST最低库存闸门设为39/1009。注意这些是**源码静态定义与登记数**，而非1009/1009 Runner执行成功。

| 序号 | Raffoul脚本 | Python unittest方法定义数 |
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
| 37 | `scripts/test_raffoul_round23_switch_sensitive_neutral.py` | 48 |
| 38 | `scripts/test_raffoul_round24_weak_ues_and_vacuity.py` | 66 |
| 39 | `scripts/test_raffoul_round25_example617_optimal_ball.py` | 38 |
| **合计** | **39份** | **1009** |

本轮的38项测试主要覆盖 §6.5 原例6.17：半径`sqrt(3)/2`最大原点中心不变闭球、精确Lyapunov恒等式、SOS因式分解、每两步能量不超过3/4、半径超过阈值的一步出球反例。**有限步代数核验使用Fraction；较长轨道不再滥用几十步Fraction二次递推**，因其分子分母规模平方膨胀、会使CI超时；长轨道采用浮点数值回归+显式容差，并与独立符号证明严格区分。

另外新增了两个**不计入上述数学定义数**的来源身份机器审计工具：
- `scripts/audit_raffoul_source_provenance.py`：按ISBN 9780443314926、338页、官方各章范围和8个历史“PDF物理页”源码标签查证Q0；目前因原文件缺失而报告Q1原文来源状态legacy_unmapped。
- `scripts/audit_kelley_second_ed_source_provenance.py`：第二本独立认证Kelley/Peterson第二版并拒绝混书，真实同版数学Q1=0页/Q2=0题/Q3=0图。

Kelley第二版自己的15个ElegantBook模板方法+26个来源方法=41个**非数学内容**测试定义，不能混入Raffoul的1009。历史270道不同原编号题的Q2去重追踪数不因修正旧例增加，且这些追踪数据不能替代未取得的英文源数学Q1核页。未取得完整CI远端Runner成功、整书XeLaTeX与PDF每页视觉Q5/Q6，继续记为待验。
