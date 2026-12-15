# 第23轮Raffoul数学回归完整台账：37份脚本 / 905个方法定义

日期：2026-11-22。第22轮已从私有GitHub分三批完整读取前36份脚本，逐份确认857个方法定义（批次312+222+323）；本轮新增1份48个定义，并已实际回读新脚本源内容和工作流的三处注册。故**37个脚本、905个Python unittest方法定义**有逐文件来源依据。下表完整列出所有脚本，未把静态AST工具或Kelley第二版35个工程/书目测试混算。

| 序号 | Raffoul数学测试脚本 | 方法定义数 |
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
| **总计** | **37份已注册脚本** | **905个定义** |

**证据边界：** 这些统计数是脚本代码中的标准Python `def test_...`方法声明数，并非远端GitHub Runner真正执行成功数量，不代表源原编号习题覆盖数或独立数学定理数。新脚本共48项，其中32项用于线性单次切换严格核界/历史窗口、16项用于非线性tanh实际切换例。旧版第22轮36份/857是已实际全部回读的独立证据，新版第23轮新增源本轮回读；工作流每份应在push过滤、PR过滤和unittest命令登记各一次。AST审计最低门槛现已调到37/905。

本轮数学关键结论：旧变时滞核对仅切换一次的例有$C_{\rm old}(2)=1257/1250>1$、极限76/75>1；切换敏感线性核统一≤24/25，另直接得三步窗口因子29/50；加入$tanh$乘积非线性后，新核≤433/450而旧核趋于457/450，直接三步窗口因子581/1000。均已写回chapter-07-part-723.tex并以独立Fraction和轨道运算复核。Q1原英文源页无新核、Q3原图、Q5整书XeLaTeX/PDF、Q6真实Runner均仍为未验收。

Kelley第二版独立工程/来源测试15+20=35项，可信原同版数学正文Q1=0页、原题Q2=0道、原图Q3=0，绝不混入Raffoul的905项。
