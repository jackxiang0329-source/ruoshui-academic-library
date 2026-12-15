# 第21轮：Raffoul全量数学回归定义清单（严格证据区分）

- 日期：2026-11-22。
- 第19轮已有32脚本、731个方法定义，经过该轮直接逐份读取GitHub代码计数；第20轮新增2脚本/56项；第21轮新增1脚本，先30项后追加12项，最终42项。
- 本轮累计由可核对的已提交脚本内容和历史逐项台账得出：**35份数学测试脚本、829个unittest方法定义**。以下不包括本书的AST盘点工具（工具不是数学unittest），也不包括Kelley第二版独立的27项排版/书目方法定义。
- 下面是**已经存在于源码并登记工作流的测试方法定义总数**，不是数学问题去重个数，不是829/829在实际GitHub Runner成功，不是Q1/Q5/Q6验收证据。
- 在.github/workflows/raffoul-strict-qa.yml中，数学脚本应各在push路径、PR路径、unittest命令共登记3次。scripts/audit_raffoul_test_inventory.py已设最低门槛35脚本/829定义，并在Runner启动后使用AST动态复核；本轮尚未取得其真实Runner的运行结果。

| 序号 | Python数学回归脚本 | 定义数 |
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
| **合计** | **35份** | **829** |

## 质量门槛

Q2原题去重和数学命题证明须独立于测试方法总数评估。历史270个不同原编号题已有可追踪Q2材料仍保留旧数；重复复核第6、7章旧例/定理和添加回归，不提升这一去重覆盖数。

代码层的“AST已定义/工作流已登记”、自动化Runner实际执行成功、XeLaTeX编译成功、PDF每页视觉通过、同版英文原页逐式一致，属于不同证据层。只要没有真实日志/图页就不得在台账写“终验通过”。

Kelley–Peterson第二版本轮新建的12项书目权威来源核对加此前15项ElegantBook工程测试共27项**非数学内容定义**，严格留在第二本账簿，原Q1正文=0页、Q2原题=0道、Q3原图=0。
