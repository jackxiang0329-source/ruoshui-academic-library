# 第八十二批固定源码审计：几何分支、相对映射锥及 HodgeKill

基线 7367033b8a43e51342c33227eb0136e4a49dbf2c（第500章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。P = src/Development/WeilBound/CoreStatements/PadicHodgeComparison/；G = P/EtaleCohomologyComparison/BocksteinBaseChange/SmoothGaloisGeometry/；H = P/HodgeSurjectivity/；B = src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/。以下为实际读取的源码及关键证明片段，不是内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| G/Geo.lean | bdd66fc50f2bee29f37551d185d34eeba34ec05e | comp、geo 入口 |
| G/CompactSpaceOfIsProjOver.lean | d00ff285e975a099d1eaf0551253306d6e150e75 | geoMain、分支置换、开嵌入同构 |
| G/IsOpenConnectedComponent.lean | 4e64bd720ee7c2ee2a2df8c700fcc6d66184de3c | 开连通分支、轨道下降、galMap 反变 |
| G/ExistsGalMapApply.lean | d245e713bd574148069627a93b3553207e67ad90 | 仿射图及同纤维点传递 |
| G/IsOpenStabilizer.lean | 7ee65b674e0a8fb4db1e7ae9344a5e9278f2a7cb | 张量作用、不变量、开稳定子、同收缩传递 |
| G/CompGood.lean | 4527238e873379e77fdeacd6ce24818cbfe9a903 | 半稳定泛纤维光滑、compGood |
| G/CompSm.lean | b9fa4716fedcd7ba254ab8b6447896037e9ff747 | 开闭子模型、正规性与泛化 |
| G/ConnectedSpacePullbackOfIsIntegral.lean | eed02f25e5107b5c10a5f23bec715223e6562505 | 泛纤维非空连通、compM_of |
| H/OntoAllOf.lean | e2203baaebeb46a9d484a4f98bbe8e6732b28434 | Parts.hodgeKill |
| H/CupSurjectivity/ProperGenMap.lean | f5d6d6852dd13b70936281338c9515ccd27d3c64 | killR、Dat.kill |
| H/NullClassVanishing/ClsZeroOfNull.lean | 9c55db7cfd083c1aeb698df2711a336b68c1e682 | rel_right、null_of_B、main、killOf3_pf |
| B/MemBOfSub.lean | e2f37dfe02d5865ab80ed137c9272f2ab3f09288 | cone、kill、secM_eq、coneKillOf |
| B/RelNullCast.lean | c76f416bcd1ace5dfdfc1c044f4c367954f385f4 | relKillOf |
| B/DCupZero.lean | 41720edd5dccf810af1ed2b433080aa1b43a5dec | kill_over、cov_kill 输入、relNull_top |

另实际读取本仓库 chapters/205_212_null_gram_density_boundary_audit.tex（blob 6a344dc632a8d6b7d2404a15bfcb7bae17d8d828），第211—212章。对固定镜像进行了 SchwartzBruhatConvergence、SiegelWeilPureFormCase 名称搜索，定位 LocalInductionFinitePlace.lean 和 SiegelWeilFiniteVolumeCase.lean 的直接定义与蕴含接口；搜索结果不是完整的传递依赖分析。

501：正规连通模型的非空整泛纤维，开闭分支保持 Good/Sm。
502：张量不变量与稳定子开性，有限支撑，不预设 R 有限维。
503：有限层素理想避让和范数乘积、无限层 profinite 紧性，给同收缩传递的独立纸面机制。
504：Noetherian 连通分支开，闭满射下降饱和轨道，得到传递；保留反变方向。
505：cosieve 右相对杯积，普通边界乘相对闭元仍为相对边界；零次边界单独处理。
506：映射锥 d²=0、局部截面修正、全局投影满射消灭障碍；OneSurj 仍为输入。
507：除子局部数据及 cov_kill 的接口，HodgeKill 的两种分支均通过相对边界与 RelInj 证明；底层局部同伦未逐项重证。
508：等秩 Euler 反例保持，绝对对数可和的充分判据；不能由过强假设失败推出终端命题失败或成立。

仍需审计 cov_kill/OneSurj/RelLift/RelInj 的底层几何、Gysin、Kunneth、权重迹、torsion PBT、PD.invdR/LocTied、ConeLocal、Rees 局部 NI、Harris–Taylor、FixK/GeoStep、Siegel–Weil/VWin 的实际终端传递依赖。未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。GRH 尚未独立证明。
