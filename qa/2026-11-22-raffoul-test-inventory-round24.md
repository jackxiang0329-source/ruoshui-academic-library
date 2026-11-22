# 第24轮 Raffoul 全库回归脚本实读清单

**2026-11-22 从GitHub当前严格工作流重新提取并逐份读取全部38份Raffoul数学脚本**，分四批计数得 **257+182+243+289=971** 个Python标准unittest方法定义。全部38条路径确有文件内容且在严格工作流的push过滤、pull_request过滤和unittest命令各登记一次。注意：这是代码定义与登记的静态证据，不是971/971运行通过。

| 序号 | 数学Python脚本 | 定义数 |
|---:|---|---:|
| 1 | scripts/test_raffoul_math_qa.py | 55 |
| 2 | scripts/test_raffoul_ch1_ch2.py | 32 |
| 3 | scripts/test_raffoul_ch2_mid.py | 31 |
| 4 | scripts/test_raffoul_ch3_ch4.py | 30 |
| 5 | scripts/test_raffoul_ch5_strict_qa.py | 25 |
| 6 | scripts/test_raffoul_ch5_floquet_qa.py | 22 |
| 7 | scripts/test_raffoul_ch6_round6.py | 31 |
| 8 | scripts/test_raffoul_ch7_round6.py | 9 |
| 9 | scripts/test_raffoul_round7_neutral.py | 13 |
| 10 | scripts/test_raffoul_round7_variable_delay.py | 9 |
| 11 | scripts/test_raffoul_ch4_round8.py | 19 |
| 12 | scripts/test_raffoul_ch3_round8.py | 36 |
| 13 | scripts/test_raffoul_figures_round9.py | 16 |
| 14 | scripts/test_raffoul_phase_figures_round9.py | 13 |
| 15 | scripts/test_raffoul_round10_source_borders.py | 14 |
| 16 | scripts/test_raffoul_round11_fig56_source_fidelity.py | 16 |
| 17 | scripts/test_raffoul_round11_ch3_originals.py | 10 |
| 18 | scripts/test_raffoul_round12_equilibria_jordan.py | 22 |
| 19 | scripts/test_raffoul_round12_fig55_fig56_source_alignment.py | 14 |
| 20 | scripts/test_raffoul_round13_saddle_source.py | 22 |
| 21 | scripts/test_raffoul_round13_jordan_original.py | 26 |
| 22 | scripts/test_raffoul_round14_linearization.py | 30 |
| 23 | scripts/test_raffoul_round14_example517.py | 12 |
| 24 | scripts/test_raffoul_round15_equilibria_floquet.py | 27 |
| 25 | scripts/test_raffoul_round16_lyapunov_audit.py | 30 |
| 26 | scripts/test_raffoul_round16_periodic_example72.py | 18 |
| 27 | scripts/test_raffoul_round17_volterra_criteria.py | 30 |
| 28 | scripts/test_raffoul_round17_variable_delay.py | 28 |
| 29 | scripts/test_raffoul_round18_volterra_history.py | 22 |
| 30 | scripts/test_raffoul_round18_nonlinear_neutral.py | 20 |
| 31 | scripts/test_raffoul_round19_large_contraction_counterexample.py | 25 |
| 32 | scripts/test_raffoul_round19_periodic_zero_coefficients.py | 24 |
| 33 | scripts/test_raffoul_round20_example619_instability.py | 32 |
| 34 | scripts/test_raffoul_round20_large_contraction_domain.py | 24 |
| 35 | scripts/test_raffoul_round21_periodic_auxiliary_sharp.py | 42 |
| 36 | scripts/test_raffoul_round22_neutral_history_domain.py | 28 |
| 37 | scripts/test_raffoul_round23_switch_sensitive_neutral.py | 48 |
| 38 | scripts/test_raffoul_round24_weak_ues_and_vacuity.py | 66 |
| **合计** | **38份数学脚本** | **971个定义** |

与第23轮相比，新增1份/66个方法定义：scripts/test_raffoul_round24_weak_ues_and_vacuity.py。其主要检查**p≥q=r的条件可满足性必要关系**、本书较弱UES定义不能自动推出通常一致Lyapunov稳定、以及原例6.18在满足当前定理假设时仍不具备线性增益型强UES。曾检查出测试源文字锚点把“本书较弱UES定义”遗漏UES字符，已修正并与正式TeX逐项回读对应。此举避免把测试自己误写也计为数学结论通过。

独立的AST登记审计scripts/audit_raffoul_test_inventory.py已提升最低门槛38文件/971方法定义；但本轮没有真实GitHub Actions完整执行结果，也没有整书XeLaTeX和PDF每页视觉终验。历史270个不同原编号数学题Q2材料追踪数不能因复核旧定理和方法增量而重复提升。Kelley–Peterson第二版35个工程/来源方法定义属于另一书，数学Q1=0原页、Q2=0原题、Q3=0原图，不计入此表。
