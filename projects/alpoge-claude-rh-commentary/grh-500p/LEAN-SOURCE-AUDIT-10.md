# 第二十八批：PNT 解析叶独立重构

2026-11-24。基线 5ef080b38201687052d180a0dea04af237c5905a。未重新取得原 PDF 的对应页，未声称本批已逐页比对原 PDF。

直接读取固定 Lean 原始提交 40e56bab026552e089d7afcfeff08d2defb9c005 的 src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/ 下：

| 文件 | blob SHA | 本批对应 |
|---|---|---|
| PNTExplLF.lean | 18e0d2bf01a9ab9b4a8da299cdda850d09a0d7e4 | exLF_growth, exLF_lower, exLF_differentiable, exLF_one_ne_zero, exLF_re_lt_one, exOrd_pos, exOrd_eq_one |
| PNTExplNeg.lean | 6428de672ec611b7433d951caf9c027712b0ecd9 | ex_negLD_bound 使用的 l_log_deriv_right |
| PNTExplLoc.lean | 365ba981899769b51578238ca34eb658d116ed02 | ex_landau_ord_core, ex_landau_ord |

第95章用直接 Abel 和 Euler 乘积方法替代源增长和逆界的上游调用；第96章证明经典无零线，不声称重写全部解析延拓；第97章直接证明 Landau 常数，非原 tactic 逐行对应。边界注意：非主周期和为零仅用于非主；实部1无零并不限制临界带全部零点；Tonelli 的非负性来自实字符卷积；闭小盘零阶数不丢边界；无零因子只在半径r/3的小盘取全纯对数。常数均与 M、χ、t 无关。

剩余：全平面解析延拓作为明确经典输入；全右侧平滑 Perron 公式及其核对、zero_count_first/second、SiegelLower、强化零域及更大算术—谱主链仍需逐层中文重证或明确外部依赖。无本项目 Lean kernel replay 或成功 PDF 证据。引用固定源码不是本项目的独立机器验证。
