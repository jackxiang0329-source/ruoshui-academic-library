# v0.114 假设与局部循环审计

| 输入 | 使用位置 | 显式性及状态 |
|---|---|---|
| 非主 L(1,χ)≠0、解析性 | 定理1、引理2 | 经典定理，DLMF 精确定位 |
| 固定 N0、有限特征集合 | 定理1 | 明示；不能扩充为增长导子 |
| F 可测且满足 u≥y 的实际统一素数误差 | 定理2 | 明示；对真实字符由 psi_thin 供给，尚未重构 |
| R(U)/U→0、R/u² 绝对可积 | 引理2 | 明示；由上述尾部实际估计推出 |
| 对数导数盒估计 | 引理4 | 明示；kappa4_loglog 的 tail_contour、tail_diff_schi 未闭合 |
| stage1、stage2 两阶段坏集合比例 | pair_share、pair_exists | 源直接调用，真实估计未闭合 |
| 同一 q,d 全窗口共同有效 | PairGood.bounds | 显式；不得按 y 更换见证 |
| zFRDirichlet、explicitFormula_closed、zerosWindow_closed | psi_thin | 直接调用已定位；未完成传递证明项审计 |
| HostFactsS、几何族、ch_top、ChainTied、EFamC | 总主链 | 旧义务仍开放 |

局部依赖（输入→输出）：
经典 L(1) 非消失→有限 NoExc；实际 psi_thin→尾积分可积及参数吸收→QH.thin；stage1+stage2→pair_share→pair_exists→pairEx（另需盒估计、诱导读取与 Rows）→PairGood.bounds→boundedTw→EAtH.bdG。新增初等分析没有调用最终 H。NoExc 与 ZeroBox 是真实前件，不是所有特征的已证明结论。尤其 PairGood.bounds 仅为可选扭曲族的全窗口界，不能升级为任意固定特征的全尺度 GRH 界。局部依赖无发现循环，不代表完整 Lean 传递图已经审计。

下一轮应展开 Stage1Succ.lean、CharOf.lean 中 stage1/2 实际坏集合估计，并核对显式公式、零点密度与尾部盒估计的真实证明。禁止用最终 H 回填这些前件。
