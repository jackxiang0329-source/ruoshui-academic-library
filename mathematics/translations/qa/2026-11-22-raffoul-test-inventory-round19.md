# Raffoul回归脚本逐份盘点与持续防漏审计（第十九轮）

日期：2026-11-22。承接第十八轮台账682个方法定义/30份脚本；第十九轮新增25+24=49个定义/2份脚本，得到**731个定义/32份脚本**。本数为**源码中的`def test_...`方法定义数**，不等于GitHub Runner的731/731实际通过，更不是实际数学独立命题数量。此表由本轮直接连接GitHub逐份读取此前30个工作流脚本并计算方法数，新增两份在创建后回读核对；不伪称执行了所有unittest。

| 序号 | GitHub脚本路径 | 方法定义 |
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
| **合计** | **32份注册脚本** | **731** |

## 新增自动质检关口

- 新建`scripts/audit_raffoul_test_inventory.py`。在真实Runner运行时读取仓库`scripts/test_raffoul_*.py`的全部匹配文件，使用Python标准库`ast.parse`校验语法、重复方法名、每份脚本至少一个测试方法、工作流三处登记（两处push/PR过滤＋一个unittest命令）以及缺失文件，生成精细JSON清单。
- `.github/workflows/raffoul-strict-qa.yml`现将上述AST盘点放在数学`unittest`实际执行步骤前；最低阈值设为32份/731项，未来若增加则不允许因误删或未注册而静默降级。**本轮只证明源代码及工作流步骤已提交，未取得本次远端Runner成功日志。**
- 需要区分`ast.parse`通过（语法静态检查）、`unittest`运行通过（数学程序回归）、英文同版逐页对校Q1、XeLaTeX/PDF终验Q5等不同层级。任何一层不得替代另一层。

## 两本书分账

本盘点只针对Raffoul数学脚本。Kelley–Peterson第二版此前15项是`scripts/test_kelley_second_ed_scaffold.py`中的排版骨架测试定义，**不计入731个Raffoul数学定义**。第二本可信同版英文源Q1=0页、数学原题Q2=0、原图Q3=0，本轮仍未得到可逐页核验的原件。

## 本轮数学重点

新第十九轮回归`test_raffoul_round19_large_contraction_counterexample.py`证明原式(7.2.27)允许核绝对和K=3/2，校正后的映射在交错序列输入下距离放大4/3，确实无法无条件视为大压缩。`test_raffoul_round19_periodic_zero_coefficients.py`证明允许零系数的经典二周期前向迭代公式并验证非零唯一二周期解。完整证明及修改点另见本书`qa/2026-11-22-strict-qa-round19.md`。
