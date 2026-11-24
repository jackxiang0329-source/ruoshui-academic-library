# 第四十二批固定源码审计
基线 7c27cfab11ca1186efa8a49fc8f94364fd8c7360（第180章）。固定外部镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取：
- src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean — 1298275dd0df724046fbed7142999f2565385a69：rhoH、opU、opD、opF、OmV、LocDataV、WeilRepresentationIrreducible、WeilOperatorsPreserveSchwartz、MetaplecticOperatorClasses、MaximalCompactFiniteness。
- 同目录 IsGoodV.lean — f08715719bf7871972d9391f8d8552bb5ebdbf82。
- src/Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean — 525618b770cb535fd890f10277af11ffbe76af40：IsCMExt、IsHermND、sigR、hR、qR、BR、SelfDual、IsCharAF、psiV、IsSB、HA。
- src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean — cb758a6c5f78e610b8f946d4b733d07902b15f5d：OnH、SW1a1、SW1a2、SW1b1。

181：qR=B1(x,x)/2 是源定义；局部二次可分代数包括分裂情形；全球非平凡角色的每处非平凡性经局部加法对偶、不同理想 CRT、Minkowski 迹对偶和有限 adeles 稠密性证明，非源定义直接蕴含。源 SelfDual 的反演附带可积性前提；格指示 Fourier 紧支撑保证可积，进而确定 Haar 归一。经典局部加法对偶为明确输入，参考 https://kskedlaya.org/cft/sec_adelic-fourier.html 。
182：无连续性 Schur 性及真正代数不可约性，使用有限陪集和、非退化双对偶及有限角色投影。
183：三种算子逆、酉性、协变、HA 等距作用；核对正号 Fourier 与行向量右乘。
184：精确 Bruhat 分解、组合次序、射影唯一性；全函数空间上线性补空间延拓，不误称所有函数 Fourier 可积。
185：主同余子群固定向量、有限射影轨道、好格球向量；不声称有限个实际相位后向量。
186：限制张量、有限相位与有理分裂。无穷处射影唯一性明确依赖经典 Stone–von Neumann Hilbert 定理，不声称无连续性 Schur。得到单位圆中心扩张，不把它当作已证元辛双覆盖。
187：Theta 核对有理群不变性及紧商绝对积分；不以紧商条件代替实际非紧群。
188：源 OnH/SW1a1/SW1a2 的真实量词、绝对积分义务及定量截断验收条件。尚未证实际 cusp 分层、体积与格计数指数，不计作 SW1a2 完成。

第181章闭合上一批的三个纸面前提。第182—185章重构对应局部声明的数学内容，不等于 Lean 类型实例和 tactic 逐行认证。第186—187章为标准数学实现，源实际算术数据匹配仍待证明。GL3 实际三素数几何排除集、非紧 Theta lift、上同调谱匹配仍未闭合。未重读原PDF，未执行独立 Lean kernel replay，未确认 XeLaTeX 编译。
