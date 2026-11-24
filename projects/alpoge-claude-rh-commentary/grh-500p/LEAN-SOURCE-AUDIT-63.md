# 第八十一批固定源码审计：Gysin、迹次数、射影丛与 EtSide

基线 1a44cd9177ec08391931b2395df64ef1ce4324fe（第492章）。固定 [Lean 源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。K = src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/KunnethLefschetz/；T = 同级 TranscendenceTraces/。以下为实际读取声明和证明片段，不是独立 Lean 内核验收。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| K/PQOnto.lean | 0971045ee3444ff9ae240af7ae54c0b9da2a39d7 | tors_of、qOnto_holds |
| K/InjLHolds.lean | 573c5d7c446f809cef8c1810ab69449598e58eb9 | 泛纤维秩正性、迹左逆 |
| K/PPnCls.lean | 9adcbd83e27b330007c4f70873cebc018ec1784e | 顶次非零点支持类归纳 |
| K/PFinSupp.lean | 3398057ced462064339e3878c1e0e893e333e102 | 逐点剥离与重复像 |
| K/DiagonalPullbacks/PPBLim.lean | 648fbe7b7614675ae4c481b5b957db396a8130fb | Psi_bij、pi_bc、powL |
| K/DiagonalPullbacks/PPBQOf.lean | a4c6cb337f03061186d87a6271488c9161c37229 | PBQ 张成、低次独立 |
| K/PKunBij.lean | aabdacc0eb0382505395ba9d79da99ba3b29989d | KunIso 输入 |
| K/KunLHolds.lean | a5f1f017f7b527b16a7512a97c011843b46bd896 | 外积张成及积分构造 |
| src/Development/EtaleCohomology/EtaleTrace/LKunnethCut.lean | 1a96214a39a5d8596ba5608e2620ca10602a917a | 纯张量识别 |
| K/TrInHolds.lean | 3d2b895d44301d132b4f3208ab673a450704fb05 | TrIn 组装 |
| T/AllHolds.lean | 5df0ccf0ed907eafd8451544f9e9a428343d2601 | 权重、torsion、adic 接口 |
| T/IsolateSpecHolds.lean | 61b0d9ebe9ce191dc9294f6c7cf0de535dba6047 | 权重粘合及迹依赖 |
| T/PTrDeg.lean | 1f71663bf255793d9f45a26ce67099f53cbfcaeb | 迹推前及常权 |
| T/PNwtDeg.lean | 94fed9c8ecb57be3ca37dbd5032fd4505ccf00f8 | 泛纤维重数与次数 |
| T/PTrDegQ.lean | 30a1aa358b0b2b077469e2fd979b8b08666ed678 | 逐层迹及有理化 |
| K/ProjectiveBaseChange/PDualSum.lean | 9dcc59a024a9499626641c90f4eeb90188b2caca | 单分支顶次生成元、对偶张成 |
| K/ProjectiveBaseChange/PullbackComp.lean | 999497c0e0f9b433aaf92867bb1614b55b40e977 | 反变置换与非零标量 |
| K/ProjectiveBaseChange/PIntFun.lean | d48555907c5a8c5027a8ff87500cdd8d9caff765 | 整 cup 泛函清分母 |
| K/ProjectiveBaseChange/PCupEx.lean | ed8d5d0b37718169bdbc38ca0addb2743237fa73 | 相容 cup 见证 |
| K/ProjectiveBaseChange/AdicTopOf.lean | 8bda97885610b348103470b85acb2865a53442a0 | comp、fin、dual、传递性 |
| K/ProjectiveBaseChange/AdicTopHolds.lean | cf8aceb38a4a65c2ef69f05543862f2d8a5cb66a | EtSide、EtFin 组装 |

493：有理限制为零需消去挠核 c，再用有限原像纤维相容提升，最后除 bc。
494：泛纤维长度含非约化重数；逐层迹乘 d 经张量扩张，特征0消去 d。
495：从 P^0 单位类经超平面 Gysin 注入及仿射消失构造非零点支持类。
496：逐点剥离，重复点像单独处理；不要求点类独立。
497：逐层唯一分解直接给相容性；有限直积张量扩张；N>=2 的低次独立。
498：实际 Kunneth 映射与给定 KunIso 在整纯张量一致；积分由逆同构定义。
499：分支顶次生成元及对偶泛函张成、整 cup 清分母、反变置换。
500：EtSide 的分支双射、联合单射、有限维、超顶消失及指定分支 Galois 传递。第500章不是页数或 GRH 完成比例。

保留 Gysin 逐层支持正合及有限性、Kunneth 底层定理、权重迹 sheaf 与 nwt 粘合、torsion PBT、CompM/Geo 的几何构造及 Galois 传递、PD.invdR/LocTied、ConeLocal、Rees 局部 NI、HodgeKill、Harris–Taylor、FixK/GeoStep、Siegel–Weil/VWin 与终端传递依赖。第211章反例保留。未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。GRH 尚未独立证明。
