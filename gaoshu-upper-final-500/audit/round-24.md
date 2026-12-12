# 第二十四轮：竞赛级综合题升级与详细解析

基于第二十三轮源码，实质改写14道（填空3、选择4、判断3、证明4），全部重新撰写解析，保持五种题型各100道、七章配额、选择答案分布与判断正误分布。10道原中等综合题升级。评级属于编者初审。

| 难度 | 第二十三轮 | 第二十四轮 |
|---|---:|---:|
| 基础 | 0 | 0 |
| 中等综合 | 69 | 59 |
| 较难综合 | 226 | 230 |
| 原评级压轴 | 205 | 211 |

原难题441道（88.2%）。新增6道竞赛级编者初审题：TK021、PD007、PD091、ZM055、ZM076、ZM081，累计90道（占全书18%），距250道硬指标尚差160道。121道其余原压轴待新版竞赛标准复评，不自动计入。无独立专家或学生实测认证。

## 内容与独立考点
详见 revision24.tsv、topic-register.tsv。新题包括局部最优化包络的统一余项估计、阶乘分段函数接点跳量、非对称积分核一阶矩消去、交换映射公共不动点、自治方程增长峰与慢速间隙反例、中心平均不等式的严格二次扰动反证、双零矩正交余量及正函数倒数积分乘积锐界。ZM055 采用严格二次扰动，区别于 ZM054 的固定权重凸性反证；ZM076 的正交二次余量区别于 ZM086 的非负双矩最优密度。500个主考点名称互异，规范化题干无完全重复；唯一文字相似候选 XZ057/JS058 仍沿用历史复核保留结论。尚未完成全书全部两两数学语义审查。

## 实际验收
- assemble.py --check、verify_topics.py --check 通过。删除18项对应换题前的检查，新增38项；16套脚本全部实际运行通过，共769项关键式检查，其中计算题204/204，覆盖100个计算题题号。关键式与有限实例不等于完整形式化证明。
- 首次兼容编译 ZM076 等号函数行内公式溢出，改为独立公式后重新合稿，双次 XeLaTeX 兼容编译通过，共154页；七类日志检查均为零。
- 实际PDF 1000个命名题号锚点、1500条导航通过，100道选择题同页四选项文字检查通过。渲染核看 ZM076 代表解析页；全文逐页视觉审校尚未完成。
- PDF SHA256：c2947715aa7a3ca1f37a3dee5460ecf42a1d56d63ab91be4753fe63a902bdc54。正式 ElegantBook 类及许可证仍保留，当前临时环境缺少正式类文件，仅验收 ctexbook 兼容版；远端 CI 与正式编译待验收，不标记为出版定稿。
- apply_revision24.py 仅用于在上一轮源码上复现，不应对当前题稿重复执行。

## 17份实测修订文件 Git blob 指纹

- 01-fill.tex: `27f0849920b9717f2235466e6ada652b30a5d6b1`
- 02-choice.tex: `53f241cc6b1952546ae3abc5046c703ad6b57ca9`
- 03-judgment.tex: `229b216799b47d6e3ca161674cebe11c3876d626`
- 05-proof.tex: `7a1deb6fdb0e93df2554dfa8a39851aea6a7b9b2`
- apply_revision24.py: `aa437c5e9a268fb171fc0be512668cb5955a22da`
- audit/topic-similarity-24.tsv: `d9305d23cacf05e05d962bbcb9df3874cc7275ef`
- build_book.py: `72d4c726fa3d57997a46a0f33ea1510ae190a1f7`
- generated/answers.tex: `7cebc69c28123d6d793e3bd7a13f21d321f5d207`
- generated/index.tex: `d7ddff3326167c6396f5d5366f7bad58e9fc4fe9`
- generated/questions.tex: `07101bcc29cde44927ffb4a1355a8089a7e17b69`
- revision24.tsv: `cd168ec86833ee4bce45d66419f3dbcdba9fecf1`
- topic-register.tsv: `479ff5a01bcc3cb1a88bb33f39f1604b56a6c084`
- verify_math.py: `9386a94bdf3d54d53013d7f9f2da23ad7600f310`
- verify_proof.py: `8b3222ef80ea7c03e8949aeb2e1705e6e7c0ecf4`
- verify_revision12.py: `9a9bbf025eaab0dbfc67b4af592d0ef7554ac0ba`
- verify_revision24.py: `8f57e6de3e11c0d1f2be6d47758aec2b038b9f92`
- verify_topics.py: `52e4b7d6e5e355ccbcf23b8d92c991568127d67a`

继续以至少250道竞赛级及以上压轴题、其余题目全部提升综合性、500道实质不同核心考点和完整详细解析为硬指标。
