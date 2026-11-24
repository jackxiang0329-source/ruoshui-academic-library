# v0.113 假设与循环检查（局部，不是全工程审计）

| 假设/节点 | 使用位置 | 是否显式 | 结论 |
|---|---|---|---|
| 整数唯一分解、二项式定理、对数积分比较 | 独立附录引理1 | 是 | 初等，无GRH |
| v(n)模≤1 | 附录定理1、2 | 是 | 由形式本原值定义得到；实际 Artin 读取仍未证 |
| a,w,w'>0；y,z≥1 | 附录定理1、2 | 是 | 分母、对数与截断范围合规 |
| HostFactsS、HostAx | closure-balance、closure-arithmetic | 是 | 实际宿主构造未闭合 |
| ThinScales | 厚薄替换 | 是 | thinChoice_host 的 QH.thin、small_zeros、hbox、realClass、oddQS_le 未闭合 |
| EAtH.bdG、bdL | 补集估计、字符搬移 | 是 | boundedTw 使用 PairGood.bounds、TwistForm、导子条件；不得从 GRH 取得 |
| ch_top 间隙界 | 有限 Fourier 到尺寸括号 | 是 | each_unit_bound_statement、errX5at_le、BNBoundsU 未闭合 |
| ChainTied、EFamC、TopG、HostExW | 统一全窗口 | 是 | 未闭合 |
| Theta lift、Galois 及几何实现 | 上游实际见证 | 是 | 未闭合 |
| 最终 H/GRH | 终端归约 | 是 | 目标，不是可调用的上游事实 |

局部有向图（箭头由前件指向结论）：唯一分解 → Ψ≤3t → 阶乘和界 → DerivInt；Ψ≤3t → LipW；DerivInt → 字符搬移；LipW 与 ThinScales → 厚薄替换；平衡、搬移、间隙界、尺寸条件 → core_gm；再与全窗口供给 → H。新增两条初等分支不依赖 H，无局部循环。全图是否存在传递循环、额外公理或隐含 GRH 仍未知；不得用 import 图或关键词计数宣称无循环。

审计限制：未运行固定 Lean 工程的内核及 #print axioms。现阶段仅核对源证明体及实际直接调用。下一轮优先从 PairGood.bounds 和 QH.thin 展开真实输入，尤其排查是否假定目标零点结论。
