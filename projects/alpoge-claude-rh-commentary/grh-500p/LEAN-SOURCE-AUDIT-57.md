# 第七十五批固定源码审计：Hodge–Tate 单射、相容提升与 period 配对

基线 9b8d2a1c618bda79445d71ac784623c719f1d894（第444章）。固定 [源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。路径相对于 src/Development/WeilBound/CoreStatements/PadicHodgeComparison/EtaleCohomologyComparison/HodgeTateResidues/。以下为本轮读取的声明及关键证明片段；不是逐行完整 Lean 语义审计。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| SumCoord.lean | 80c4ca053eaef53f0fd7595e04c92a9b42944c18 | pure_cup、pure_pow、top_ne、key1、key0、conn0、reduce、inj_of |
| KProps.lean | b43fd27c5ffd5e49af7f075057458940b0215d1a | KTop、KFin、KForm、DlogClassExistsUnique |
| Half1.lean | 97c7ee8ef129061ada070a0fa20e69fa7b4030b0 | 12项 Half1 接口 |
| ExistsIsLiftOfEtP.lean | 4a68275bc1db593bb1a520a7ebc375fdbc21226e | Lvl、lvl_all、eq_of、fam_ex |
| EpsTA.lean | 8aa67734ae303336488339e47c026fbe8a8ef08d | eps_tA、tFil |
| H1LiftNaturality.lean | 9b730331f4c55d20194a233f800c7d59bb77d055 | 整类提升加法、标量、位移、Galois、自然性 |
| GTSmul.lean | 03aae61f4a098a2fc74991f450d30d1bcf1ff812 | indep、gT_act、hV、pre_of |
| HalfGaloisOfCompatible.lean | 05d2783842463d96abf2e239743fc7ed429c18f7 | half_galois_of_compatible、half2Of |
| CrisSurj.lean | d9b47210c326994fe3fe85730642dfbff8d7bb37 | crisSurj、br、red_ex、lvEx_of |
| LvLink.lean | 0fcb6d30360ff5fdd610b9b7390a6eccdafaf695 | lvEx |
| LatLink.lean | 596e319d460595d21c88aa6de811ce66bb5cad6d | dp_of_char、levHyp_ex、lev_good、levSys_ex |
| PowZeroSmul.lean | 3ed779b6eb10e87cf65c0f7fc82a712ef436c74f | rho_sh、rho_cup、rho_one、mu_sh、mu_cup |
| FirstChernHodgeTateCompat.lean | d3430982eac218eda29b6a934bccd4f9416a09f3 | dlog_sub、dlog_mem、z_ex、red_eq 片段 |
| TfBaseField.lean | 3d82d6dd43db718698b499338789c92457fae8f3 | kFin_of、杯积与拉回接口前段 |

445：纯权 cup、单位与第一 Chern 类幂非消失；KTop 作为几何输入，不能由 c 非零推得 c^d 非零。
446：有理张量的共同整分母、杯积收缩和反对角有限和的消去。
447：顶次非消失经 Galois 运输到全部顶次生成元；cup 泛函张成全对偶，推出连通模型 Inj 与 Top。
448：联合单射的标量扩张与自然性下降；EtSide.comp、dual 的几何构造待审。
449：统一位移核消灭与双倍位移相容提升，不借助逆极限正合。
450：异权提升对齐、评价不变、平衡张量积构造 HTPre。
451：cyclotomic 权抵消、特征0除幂相容、分母指数和滤过权算术，格塔几何条件未独立证明。
452：有限 dlog 模第二除幂滤过首项及依赖汇合；P.c1 完整比较未重证。

本轮定位 inj_of 全部后段，并在第74批满射与秩证明之前闭合其条件式代数链，不循环引用 HTBij。未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。第211章反例保留，未证实终端传递依赖；统一 Rees 界、格塔、KTop、EtSide.dual/comp、完整 Chern、DiagEt3/HodgeKill、G3.jumpStep_of、FixK/GeoStep、Siegel–Weil/VWin 仍待验证。GRH 尚未独立证明。
