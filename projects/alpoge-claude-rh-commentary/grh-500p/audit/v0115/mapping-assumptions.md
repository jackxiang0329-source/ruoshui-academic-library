# v0.115 映射、常数与局部审计

固定 Lean 源提交 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4；路径均相对 src/Development/AutomorphicArithmetic/MeanSquareBounds/。

| Lean 文件及 blob | 实际调用/纸面对应 | 状态 |
|---|---|---|
| BadShare.lean 5cd176ccccf4c232a31c6f852536aa579320d4d3 | bsD、bs_mul_D_eq_S、bs_sum_D_le、bs_block、bs_markov、bad_share：定理1 | 条件式定理独立证明；实际 MeanSq 前件开放 |
| StagePow.lean 2f7159075ea0e309f4a7ff7e237ede7b71bbe5e7 | stage_pow、stage：引理1及参数 | 坏集并集计数完成；坏集包含关系仍需 twist_prim、ind_unique、box_of_S |
| Stage1Succ.lean 79f79fe71e41f403a4d22e5b86540410748ac7c3 | stage1：第3节 | 参数兼容完成；stage1_prim 需核对 |
| CharOf.lean 3eeed8077330efa249cde313d99d89a7c09d8ba6 | stage2：第3节 | 参数兼容完成；char_of、log_oddM、同余候选集识别仍开放 |
| PrimeSetTwoBounds.lean 45616f33334b6ef360b18a8e64c0eb325f9463b8 | MeanSq、Box、GoodQ、GoodD、admitted、Rows | 定义核验 |
| meanSqK.lean 136f54f1321278b0ed23791fb2660ddd162bac97 | twistK、RR_le、sPsq_le、sum_cN_le、meanSq_abs | 真实均方界未证 |
| CountBad.lean 48667a14c192c3bb8938a2f876ecf447dbd1753c | count_bad_core | 零点盒坏集计数未证 |
| BoxOfS.lean 2744746f957268e351b72b7e971600b943f9ebdb | kappaC、tailK、finite_splitting_of_group | 真实盒估计未证 |

## 参数与假设
MeanSq 对每个 t、每个模≤1的系数序列统一成立；导数截断需要该完整量词，不能只用固定特征的点态均方界。子窗口 L≤W≤2L，变点平方和≤4CL log(2L)|P|，坏集合比例≤32C L^(-τ)/τ，求和得 32C Y^(-τ)/[τ(1−2^(-τ))]。阈值与 X、Z、P、κ 无关。零点盒计数假定 Cb Q^(1/4)，Q=FU≤U^(3/2)，候选数下界 U^(9/10)，吸收余量21/40；R个基特征预算 η/[2(R+1)]。第二阶段 ε'=6ε/5，基特征数至多2φ(N0)，F=N0 exp(z)，q>(Y^K)^400。admitted 的真实同余、互素及 log m0≤4z 仍为前件。

源依赖：meanSqK→bad_share；count_bad、count_a、box_of_S、twist_prim、ind_unique 与 bad_share→stage→stage1/stage2→pair_share。仅新增条件式桥梁无 GRH 依赖。真实均方界依赖 twistK 的例外字符处理，不能仅凭该桥梁宣称无全局循环。meanSqK 的源常数为 C3+25 C1²+4 C2²+20 C1 C2+C4²，待逐项追溯。count_a 直接调用 pnt_progressions_relative_weak_holds、excBound。未执行 Lean 内核审计。

本轮新增论证仅用有限和、Cauchy–Schwarz、几何级数及初等幂比较；没有新增未经核对的外部文献引用。旧文献表继续保留。贡献是条件式证明的中文重构及参数显式化；独立专家复核尚未进行。
