# 第十八轮审校记录

本轮实质改写50道：填空13、选择13、判断5、计算2、证明17；详细解析全部重写，五类各100及七章配额、选择答案均衡、判断正误均衡保持不变。难度标签为基础19、中等综合123、较难综合202、原压轴156；难题358道（71.6%）。新标准要求至少250道竞赛级及以上；18道经编者初审列入名单，其余须复评，尚差232道（可包含原题重新评级）。非独立外审或学生实测。

已替换重复或同构的牛顿迭代、积分方差、同向单调积分不等式及部分跨题型计算题；500个主考点名称唯一，规范化题干完全重复0；相似度阈值0.55仍有7组候选，语义去重尚未完成。明细见 revision18.tsv、topic-register.tsv、audit/topic-similarity-18.tsv。apply_revision18.py 为基于上轮的复现脚本，不应重复执行。

本地实际验收：assemble.py --check、verify_topics.py --check 通过；十套数学检查86/86、191/191、18/18、29/29、31/31、37/37、29/29、40/40、39/39、62/62，合计562项关键式通过，不能代替完整证明。修订对应历史抽检。XZ061长行拆分后双次 XeLaTeX 兼容编译通过，143页，七类日志门禁为0；PDF实际1000个题号锚点、1500条导航、100道选择题四项同页通过。数学检查与编译分开实际运行。PDF SHA256 a1983131e3da0c55b62698e75b293ded5d8910ead7b12893af38f66c7f9c0ae1。正式 ElegantBook 编译、剩余解析深化及全文视觉终审仍待完成。

## 22份实测修订文件指纹
- 01-fill.tex: `f1d08865eac2de1185899e97080b495045afbc7f`
- 02-choice.tex: `355d2473b823dc53daa7b12d9a38a5da178ae579`
- 03-judgment.tex: `18025434d114d18140362760248752f2a263a129`
- 04-calculation.tex: `dd031931175debc14fe9a93e726f29d5de46a9f2`
- 05-proof.tex: `aadffaf53e70fa47e4d88ab227ef0e9b28806103`
- apply_revision18.py: `32613724f1439e5849673d3a3e8ba7dacd2eb9c1`
- audit/topic-similarity-18.tsv: `5f72bc79e8a1d1f25c9b6bdc47872bcd418a7417`
- build_book.py: `bd9d24e4357a0eec33bacd902796df6c484b827f`
- generated/answers.tex: `f03436b4eaa028733d8c25b49a008d6d41c67d29`
- generated/index.tex: `fe947c38852ace190ec637531aea47985e05494e`
- generated/questions.tex: `30c652c2a1590c44f754faa37cf980ec2ba5da5f`
- revision18.tsv: `6f9c725781a87dac6880cda1e0424f5f1b3c555d`
- topic-register.tsv: `0d993452a021b8dc328dd9c0f9788527a37741e3`
- verify_calculation.py: `c28065d27287b4b1013579f5620cf9dcc27d6668`
- verify_math.py: `c50c2ee946486d3e84924cb2dade19e06d232603`
- verify_revision12.py: `ac4cb88749284e61a9d02242fda4f7a3af72a3fe`
- verify_revision13.py: `cfb50938a1deea76886dd344370a916ca2840da6`
- verify_revision14.py: `dffcc624a74edc8a5efb1b34fb407844999d9c3b`
- verify_revision15.py: `6396f18202d2b32ba9792ca48a8cad937c6c52f5`
- verify_revision16.py: `cfa00cb7678e3fb0f232bb69c72c23b6e8e5bb9a`
- verify_revision18.py: `0bff037a63a155a2de1fc9c3575973ff2765d8d4`
- verify_topics.py: `e8aef892340d1bbadb9d83f24cd2a70071515f71`
