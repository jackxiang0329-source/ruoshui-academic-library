# XZ047—052专项数学精修及去重

基于当轮可读的 main 书稿（选择题原始 blob 3114f3186d5755e28c6620ff842a9426255ad0e0）。PR #63 尚未合并，但已显示可合并；本轮不强行覆盖并行分支。

- XZ047：极大值平方根临界尺度的次阶系数 -5/3。
- XZ048：精确最优值亏损恒等式及临界点四阶接触。
- XZ049：凹函数弦线下界给出两个最优值亏损的一致范数稳定性。
- XZ050：切点两支的二阶共同偏移，补足余项反演。
- XZ051：旧题是 ZM085 中导数能量点值约束的特殊推论，保留更完整的 ZM085，替换为曲率约束下牛顿步长的分式线性化、双锐界、不可达性及全部可取值证明。原答案B及竞赛级编者初审身份不变。
- XZ052：公切线斜率的小参数次阶修正与大参数极限。

对修改后的生成文本实际执行编号集合、登记、选择键、精确文本重复与六题源/生成解析一致性检查：题、解、索引各500且集合相同；500个互异标签，300道竞赛级编者初审、200道其余登记；ABCD各25；规范化题块完全重复0组（包含选项，不等于全书数学语义去重）；六题解析逐字一致。

本地执行 verify_xz047_052.py，10/10精确断言通过。Git blob ecf2e90fb36f45474363a7458f37e09cec2e9704。以本轮五段新增推导与替换题题干、四选项、完整解析制作 ctexbook 局部测试，XeLaTeX 双次编译2页；最终日志未见 Overfull、Underfull、Missing character、Undefined control sequence、LaTeX Error 或 LaTeX Warning。两页渲染目视检查无公式裁切；非正式全书。局部PDF SHA256 34c4d73ef640449aa180094c1b630e2cd8ebd6f1f7454a456f8cf81282d1044e。

远端更新后的 blob：02-choice.tex 6f66ec93b8a86391d689b9f0215bfe055d65f3d7；generated/questions.tex 81b55873a337d8460470b1f465dd7e5cd4d7a058；generated/answers.tex 65ecc2826a114434fdcf420f5011a1a9f2080da7；generated/index.tex 8613878b07614f41f5c32cda2f1bebe5e3ccf341；topic-register.tsv d4b9d0a002e2bdfba7ef8fa446ef64729903c990。

本地 git ls-remote 实测无法解析 github.com；kpsewhich elegantbook.cls 未找到原版类。未执行最新全量工作副本的 assemble.py --check、全量数学回归及正式 ElegantBook 整书编译，不将局部编译冒充正式验收。历史题目仍保留在 Git 历史。
