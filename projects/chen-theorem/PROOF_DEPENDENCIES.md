# 全书显式证明依赖索引

第十八批，主稿内容对象 `3f1cbfadcca31eb8f1a3cca622ab6a042698e9f5`。由 LaTeX 编号环境中的显式 `\\ref` 自动提取，章标签与全部历史结论标签保持稳定。这里的“依赖”只代表源码交叉引用关系，不覆盖未显式引用的定义、文献输入或隐含论证，不能据此认定全部数学证明正确。

共 123 项编号证明、214 条去重的证明间显式引用。所有边均指向前文，故该显式有向图无环。每条结论仍需人工核验假设、推理和外部输入。

## 第1章 陈氏定理与问题的边界（2项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:p2` | 素因子计数与殆素数 | — |
| `lem:progression` | 精确同余归约 | — |

## 第2章 有限筛法的基本恒等式（3项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:mobius` | 精确 Möbius 容斥 | — |
| `lem:buchstab` | 最小素因子分解 | — |
| `lem:selberg` | Selberg 型有限上界 | — |

## 第3章 1966年简报的证明结构（3项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `prop:weight` | 加权扣除的组合下界 | — |
| `lem:squares` | 平方因子余项 | — |
| `lem:constant` | 正的统一下界 | — |

## 第4章 1973年论文：解析基础与引理1--4（18项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `prop:1973margin` | 引理8、9的组合余量 | `prop:weight`、`lem:squares` |
| `lem:gamma` | 平滑函数的积分表示 | — |
| `lem:gammatail` | 平滑尾部的一致估计 | — |
| `lem:sampling` | 圆周上的中心采样不等式 | — |
| `lem:farey` | Farey 点的圆周分离 | — |
| `lem:gauss` | 原特征的 Gauss 和与转移 | — |
| `prop:largesieve` | 公式(2)的独立重构 | `lem:gauss`、`lem:farey`、`lem:sampling` |
| `prop:dyadic` | 公式(3)的二进分块 | `prop:largesieve` |
| `lem:divisor4` | 除数平方的对数四次界 | — |
| `prop:polymoment` | 截断 Dirichlet 多项式的四次矩 | `prop:largesieve`、`lem:divisor4` |
| `lem:pv` | 原特征的部分和界 | `lem:gauss` |
| `lem:ltruncate` | 半平面截断余项 | `lem:pv` |
| `prop:fullmoment` | 修正后的完整混合四次矩 | `lem:ltruncate`、`prop:polymoment` |
| `lem:cauchymoment` | Cauchy 四次矩传递 | — |
| `lem:totient` | 欧拉函数权重的初等上界 | — |
| `prop:weightedmoment` | 二进模数块上的导数四次矩 | `lem:cauchymoment`、`lem:totient` |
| `lem:primitive` | 无平方因子模数的原特征和 | — |
| `lem:primitivegeneral` | 任意模数的原特征和 | `lem:primitive` |

## 第5章 转换原理与引理5（15项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:pairs` | 素数对的初等规模 | — |
| `lem:lambdaunit` | 原文 Selberg 权重的单位界 | — |
| `lem:lcmweight` | 最小公倍数的有序重数 | — |
| `prop:chen5` | 公式(5)的有限平方筛 | — |
| `lem:chen6` | 公式(6)的精确正交分解 | — |
| `lem:perron` | 轮廓积分的绝对收敛接口 | `lem:gamma` |
| `lem:weightgrowth` | 除数权重的幂次吸收 | — |
| `prop:m3` | 主特征非既约项的幂次节省 | `lem:weightgrowth`、`lem:pairs` |
| `lem:eulerrepair` | 非本原特征的 Euler 修正 | — |
| `lem:gcdharm` | 最大公因数的调和和 | — |
| `prop:m5` | 诱导特征的 Euler 修正总误差 | `lem:eulerrepair`、`lem:perron`、`lem:primitive`、`lem:weightgrowth`、`lem:gcdharm`、`lem:pairs` |
| `lem:dimtwo` | 二维筛的有限优化 | `lem:lambdaunit` |
| `lem:dimmass` | 坏素因子下的筛质量下界 | — |
| `prop:boundary` | 平滑窄边界的对数节省 | `lem:pairs`、`lem:gammatail`、`lem:dimtwo`、`lem:dimmass` |
| `prop:lemma5close` | 引理5的平滑归约闭合 | `lem:chen6`、`lem:pairs`、`prop:boundary`、`prop:chen5`、`prop:m3`、`prop:m5` |

## 第6章 导体分组与引理6的误差估计（17项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:rightshift` | 从实部2移至 $1+1/\log x$ | `lem:perron` |
| `lem:weightavg` | 筛权重的对数平均 | `lem:totient` |
| `prop:conductor` | 导体外层归约 | `prop:lemma5close`、`lem:totient`、`lem:weightavg` |
| `lem:blockcover` | 双层分块的精确覆盖 | — |
| `lem:mobcut` | 截断逆级数的消去 | — |
| `lem:tauunweighted` | 除数平方的未加权估计 | `lem:divisor4` |
| `prop:inversemean` | 公式(14)的独立均方估计 | `lem:ltruncate`、`lem:mobcut`、`prop:dyadic`、`lem:tauunweighted` |
| `prop:inversefourth` | 公式(15)的截断逆级数四次矩 | `prop:dyadic`、`lem:divisor4` |
| `lem:kernelmoment` | 平滑核的统一多项式矩 | — |
| `prop:splitshift` | 分裂轮廓的无条件移线 | `lem:ltruncate` |
| `lem:subpow` | 筛权重的次幂增长 | — |
| `lem:pairmom` | 素数对多项式的二次与四次矩 | `prop:dyadic`、`lem:divisor4` |
| `lem:hchoice` | 截断长度的统一选择 | — |
| `prop:blockA` | 大导体块第一项的统一界 | `lem:pairmom`、`prop:inversemean`、`lem:kernelmoment`、`lem:hchoice` |
| `prop:blockB` | 大导体块第二项的两种 Hölder 估计 | `prop:splitshift`、`lem:cauchymoment`、`prop:weightedmoment`、`lem:kernelmoment`、`lem:pairmom`、`prop:inversefourth` |
| `lem:swsmoothed` | 平滑特征和的小导体估计 | — |
| `prop:m2close` | 小导体块与总余项闭合 | `lem:swsmoothed`、`prop:blockA`、`prop:blockB`、`lem:blockcover`、`prop:conductor`、`prop:lemma5close` |

## 第7章 主项与异常三因子计数：引理7--8（9项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:chen22` | 上三角变换及主项恒等式 | — |
| `lem:totientsum` | 平方自由欧拉和的下界 | — |
| `prop:mainmass` | 筛质量的统一主项下界 | `lem:totientsum` |
| `prop:lemma7` | 引理7的主项估计 | `lem:chen22`、`prop:mainmass` |
| `lem:primemeasure` | 对数尺度上的素数倒数测度 | — |
| `prop:pairintegral` | 素数对积分的精确极限 | `lem:primemeasure` |
| `lem:integral24` | 公式(24)的有理数积分证书 | — |
| `prop:lemma8` | 引理8的异常计数上界 | `prop:m2close`、`prop:lemma7`、`prop:pairintegral`、`lem:integral24` |
| `lem:omegaQ` | 有序三素数与筛后异常集合 | `prop:weight` |

## 第8章 加权线性筛与1973年定理1（11项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:product` | 局部因子的精确分离 | — |
| `prop:normalization` | 固定幂截断的归一化 | `lem:product` |
| `lem:linearhyp` | 线性筛外引条件的统一核查 | — |
| `lem:bvinterface` | Bombieri--Vinogradov 余项及重数 | `lem:totient` |
| `lem:profiles` | 线性筛函数的逐段解析式 | — |
| `prop:weightedprofile` | 加权筛的渐近剖面 | `lem:linearhyp`、`lem:bvinterface`、`lem:primemeasure`、`prop:normalization` |
| `lem:chen27` | 剖面化简与公式(27)的解析下界 | `prop:weightedprofile`、`lem:profiles` |
| `lem:cert27` | 公式(27)的整数定点证书 | `lem:integral24` |
| `prop:lemma9` | 引理9的加权下界 | `prop:weightedprofile`、`lem:cert27` |
| `prop:chenfinal` | 陈氏定理的定量下界 | `prop:weight`、`lem:omegaQ`、`prop:lemma8`、`prop:lemma9`、`lem:squares` |
| `prop:1973extra` | 已有证明稿的保守常数提升 | `prop:chenfinal`、`prop:m2close`、`prop:lemma7`、`prop:pairintegral`、`prop:weightedprofile`、`lem:cert27`、`prop:weight`、`lem:omegaQ`、`lem:integral24` |

## 第9章 固定偶数移位与1973年定理2（4项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:shiftcomb` | 固定移位的有限组合与同余 | `prop:weight` |
| `prop:shiftlower` | 固定移位的加权筛下界 | `lem:linearhyp`、`lem:shiftcomb`、`lem:bvinterface`、`prop:weightedprofile`、`lem:cert27` |
| `prop:shiftupper` | 固定移位的异常三因子计数 | `lem:omegaQ`、`lem:lambdaunit`、`lem:lcmweight`、`lem:chen22`、`lem:pairs`、`prop:boundary`、`lem:dimtwo`、`lem:dimmass`、`lem:chen6`、`prop:m3`、`lem:primitive`、`lem:gcdharm`、`lem:weightgrowth`、`prop:m5`、`prop:conductor`、`lem:blockcover`、`prop:inversemean`、`prop:inversefourth`、`prop:splitshift`、`prop:blockA`、`prop:blockB`、`lem:swsmoothed`、`prop:mainmass`、`prop:pairintegral`、`prop:lemma7`、`lem:integral24` |
| `prop:shiftfinal` | 固定非零偶数移位的定量陈氏定理 | `lem:shiftcomb`、`prop:shiftlower`、`prop:shiftupper` |

## 第10章 1978年权重及后续十五项组合（11项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:1978sort` | 平方自由候选的精确排序判别 | — |
| `prop:1978weight` | 带正补偿项的组合下界 | `lem:1978sort` |
| `lem:1978average` | 双参数平均与三阶补偿的精确表达 | `prop:1978weight` |
| `lem:1978buch` | 带已选因子的 Buchstab 差分 | — |
| `lem:1978low` | 低阈值的三次差分 | `lem:1978buch` |
| `lem:1978middle` | 第二组权重的中间素数分解 | — |
| `lem:1978recovery` | 可回收的低阈值三元组 | — |
| `lem:1978match` | 正补偿项的区域配对 | `lem:1978buch` |
| `prop:1978fifteen` | 十五项组合不等式的闭合 | `prop:1978weight`、`lem:1978low`、`lem:1978middle`、`lem:1978recovery`、`lem:1978match` |
| `lem:1978multiBV` | 固定有序素因子积的余项重数 | `lem:bvinterface`、`lem:linearhyp` |
| `prop:1978firstsix` | 直接筛六项的积分剖面 | `lem:1978multiBV`、`prop:normalization`、`lem:primemeasure`、`prop:pairintegral` |

## 第11章 半水平转换筛及数值证书（9项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:buchstabgrid` | 有限区间的整数上界 | — |
| `prop:buchstaball` | 半轴的统一 Buchstab 上界 | `lem:buchstabgrid` |
| `lem:1978pd` | 转换余项的绝对和接口 | `lem:totient`、`lem:linearhyp`、`prop:normalization` |
| `lem:1978triples` | 四个三素数扣除项的转换域 | `lem:1978pd`、`lem:primemeasure` |
| `lem:1978oneD` | 四个转换积分的一维化 | — |
| `prop:1978four` | 四阶补偿扣除项的统一转换 | `prop:buchstaball`、`lem:1978pd` |
| `lem:1978grid` | 延迟微分剖面的定向网格 | — |
| `lem:1978cert` | 积分单侧证书及整数结果 | `lem:1978grid`、`lem:cert27` |
| `prop:1978half827` | 保守半水平路线的定量下界 | `prop:1978fifteen`、`prop:1978firstsix`、`lem:1978triples`、`lem:1978oneD`、`prop:1978four`、`lem:1978cert` |

## 第12章 强分布水平与积分精化（7项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `lem:wellfactorrestrict` | 良好可分解权的限制 | — |
| `lem:fouvryexponent` | 强水平的指数代数 | — |
| `lem:fouvryprimeSW` | 素数短因子的互素分布条件 | — |
| `lem:fouvryprofile` | 强水平系数的筛函数归一化 | `prop:1978four`、`lem:1978triples`、`lem:1978oneD`、`prop:buchstaball` |
| `lem:fouvryreduce` | 两个直接筛积分的降维 | `prop:1978firstsix` |
| `lem:fouvryprimitive` | 积分包络的精确原函数 | — |
| `prop:fouvrycert` | 强水平组合的严格数值证书 | `lem:fouvryprofile`、`lem:1978grid` |

## 第13章 混合水平：尺度、筛权与矩形应用（14项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| `prop:half832` | 半水平常数的精化 | `prop:1978half827`、`prop:fouvrycert`、`lem:1978cert`、`lem:fouvryprofile` |
| `lem:fouvryrect` | 局部尺度合规的矩形覆盖 | — |
| `lem:fouvrymassslice` | 固定比例截断的主项质量 | `prop:1978four`、`lem:1978triples`、`prop:buchstaball`、`lem:primemeasure` |
| `prop:fouvrysliced` | 合规区域的强水平替代接口 | `lem:fouvryrect`、`lem:fouvryprimeSW`、`lem:wellfactorrestrict`、`lem:totient`、`lem:1978pd`、`lem:fouvrymassslice` |
| `prop:fouvrymix835` | 混合水平的数值证书 | `prop:fouvrysliced`、`prop:half832` |
| `lem:boxroughrem` | 矩形候选的任意模数误差粗界 | `lem:totient` |
| `lem:greedycaps` | 两容量的贪心分解 | — |
| `lem:boxextend` | 平方自由分块权的可分解延拓 | `lem:greedycaps` |
| `prop:iwabox` | Iwaniec 分块余项的平方自由限制修复 | `lem:boxroughrem`、`lem:boxextend` |
| `lem:multisieve` | 有界多重集与正整数筛的接口 | `lem:boxroughrem`、`lem:totient` |
| `lem:shortdelete` | 短素数序列的非既约例外 | `lem:fouvryrect`、`lem:fouvryprimeSW` |
| `lem:rectmasscheck` | 三个转换项的矩形外覆盖质量 | `prop:fouvrysliced`、`lem:fouvryrect`、`lem:primemeasure`、`lem:fouvrymassslice` |
| `prop:mix835review` | 混合水平的外引构造版证明 | `prop:iwabox`、`lem:fouvryrect`、`lem:shortdelete`、`lem:multisieve`、`lem:rectmasscheck`、`prop:fouvrysliced`、`prop:fouvrymix835` |
| `prop:wu836cited` | 直接引用三个已发表中间估计的版本 | `lem:fouvryprofile`、`prop:buchstaball`、`prop:1978firstsix`、`lem:1978triples`、`prop:1978fifteen`、`prop:fouvrycert` |

## 第14章 形式化验证与文献边界（0项）

| 稳定标签 | 结论 | 显式证明依赖 |
|---|---|---|
| — | 文献与验证边界 | — |

## 人工审校重点

1. 第4—8章：截断误差、参数统一性、非既约项、原特征和、线性筛及原论文编号对应。
2. 第9章：固定移位时尺度与剩余类的分离、负移位端点、奇异级数下标。
3. 第10—13章：十五项计数、外引Pan–Ding/Fouvry条件、标准筛主项与定向整数证书。
4. 第14章：原刊逐页校勘、独立形式化内核运行及实际排版验收。