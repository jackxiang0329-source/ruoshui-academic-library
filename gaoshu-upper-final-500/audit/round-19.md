# 第十九轮：取消基础题、竞赛级复评与相似题治理

## 内容
基于第十八轮项目树 1d5a9726861725af0241ecc20b29f1655ad2292d，实质改写32道试题（填空2、选择8、判断11、计算5、证明6），对应解析完整重写。包含原基础题全部19道；其他题同步提升或为消除相似性而改写。五类各100，七章配额、选择题答案位置和判断题正误分布保持原约束。

| 难度标签 | 上轮 | 本轮 |
|---|---:|---:|
| 基础 | 19 | 0 |
| 中等综合 | 123 | 118 |
| 较难综合 | 202 | 212 |
| 压轴（原评级） | 156 | 170 |
| 合计 | 500 | 500 |

难题382道（76.4%）。按新标准，12道新题及14道历史题逐题阅读后列入竞赛级编者初审名单，原18道不变，累计44道（8.8%），距至少250道尚差206道。标准强调非例行构造、全局论证、最佳常数或完整反例与分类；并非独立专家认证、真题来源认证或实测难度。原170道压轴评级不可直接当作竞赛级。

本轮原7组字符三元组相似候选逐组处理。新出现1组 XZ057/JS058（0.562），实际考查根式商的导数拆分与嵌套根式全轴可逆代换，人工判断主方法不同，保留。另替换 ZM001、ZM062、ZM089，消除与 ZM002、ZM034、ZM077 的同构或特例重复风险。500个主考点名称互异；规范化题干完全重复0；相似扫描只做候选筛查，不保证全书数学语义绝对唯一。详细处置见 audit/topic-similarity-19-review.tsv；新题与完整解析见 revision19.tsv。apply_revision19.py 为基于上一轮的复现脚本。

## 实际测试
- assemble.py --check 与 verify_topics.py --check 实际通过；500题、500解析、500主考点名称及题号索引一致。
- 替换已改题目的旧测试，十一套数学脚本分别80/80、200/200、18/18、29/29、30/30、37/37、29/29、39/39、39/39、60/60、40/40，共601项关键式检查全部通过。计算题专项覆盖100题号，不能视为601道独立完整证明。
- 首次完整兼容双次编译发现PD094及JS059两处长行溢出，修正排版后实际再双次编译通过，145页，七类日志检查全部为零。PDF SHA256：3e80f5a21c34c82cfb2c796af33a2e1b82d7046c16450cb24892dafb2bf52343。
- 实际PDF命名锚点1000个、三类导航各500共1500条全部通过；100道选择题同页四选项全部通过；实际渲染检查ZM001解析代表页。全书高分辨率逐页视觉终审尚未完成。
- 当前环境未取得正式ElegantBook编译证据，兼容版不得标为正式定稿。远端工作流尚未纳入全部新增脚本；本轮先将构建入口及脚本同步，不能宣称CI通过。剩余语义复核、旧解析深化、竞赛级增量及正式编译仍待完成。

## 实测文件 Git blob 指纹
- 01-fill.tex: `7fc2880fe6478ed4f329c0a409f34dd4c38ef737`
- 02-choice.tex: `b11057de80c8db9315d885ebc680c9a05a45cae9`
- 03-judgment.tex: `c14f3f1d82b5f6b96c0a3aee2748f799cd403600`
- 04-calculation.tex: `5466f448ba7a6ad1c4e706a488134f9d6e1c9500`
- 05-proof.tex: `4928e8eeb181cc7b6b4e007cbb0c0503b5d2f0aa`
- apply_revision19.py: `892ee4be12f9f4cbee19039a259711a6ede83596`
- audit/topic-similarity-19.tsv: `d9305d23cacf05e05d962bbcb9df3874cc7275ef`
- audit/topic-similarity-19-review.tsv: `7706733c1ec63b6d2f59ba7606378f4b262dfd3d`
- build_book.py: `00384472ad93440686d7ddfd87b6b2ee1a3f3536`
- generated/answers.tex: `b33a4e6b93aa137afe8db8bfa94beb397e33e381`
- generated/index.tex: `18d6a77bd8de2866115a82922c31ddd86bde2388`
- generated/questions.tex: `09710ccbb08fb309a6afc2e2279d5571e3163206`
- revision19.tsv: `33dd1be0cfa3417533603b220ccd3e2d7cd59d22`
- topic-register.tsv: `be792c112fe4eb70b2b97ad6668150938adef669`
- verify_calculation.py: `bc19367d5bde4134798a92947a8030d890e8aab9`
- verify_math.py: `f56e052fdd814a959d57bbfe9fd933fce6055287`
- verify_revision13.py: `ad35c02ad6dff7fa610683cbcf1bbdf8608f4b99`
- verify_revision16.py: `c727b799dc70f20ce1deb6322846be82fc5b9185`
- verify_revision18.py: `a89de0ea9f9ab892a2915e05fae038c906e90df1`
- verify_revision19.py: `a2908dcfa73da58c201fdba7000ad1383ca443fc`
- verify_topics.py: `fe2e4caff0e2152d2481d6021a41c9740fbce6be`
