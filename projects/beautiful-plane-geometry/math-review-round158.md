# 第158轮：121—126调和分割、极线与射影圆锥曲线主图精修

## 基线
读取第157轮README、质检规范、报告、目录、依赖索引、出版检查表、正文及共享样式。正文8552b394168f922aa7e176546c13dbf8a91beb86、目录df40aa009693bb5aad24308046b8b11c20ace2c3、依赖b38f98712ba797e833fa91eaefa0f8af2198c7b0、共享样式fa41999ee2cb2dabe7006e95721bbe1a7c8a0331保持不变。六幅原图及共享样式本地git hash-object与远端逐一一致。

|编号|处理|最终blob|
|---|---|---|
|121|加深辅助线并标调和交比|e9c492f414b50f2159b937ac750c34f92b7a5bde|
|122|补第二个切点直角、极线标签与反演乘积|2544d8d763b9590bd92480bd203134be46ca43a0|
|123|标两条极线的精确方程、区分辅助线|995e27d2da24439bd60550b25c28d41316da47ec|
|124|点划线切线、实线极线及三线名称|5be3ff3fd7fe4eb855edb6e1bbdae752d0429721|
|125|区分单位圆、辅助线与自极三角形，标三条极线并二次避让|ad534db6494f0949e7999e75f75ae5302aafe929|
|126|强化五点构型，补椭圆方程|a2432ed0df577bef9ce3c8bb098a2e063634e6b6|

六幅修订提交main，返回blob与本地最终实编译版本一致。

## 实际验收
- 本地两次运行 bash compile.sh harmonicquad harmonicpolar lahire contactchord selfpolar fivepoints，分别编译原图及修订图；125标签二次调整后再次独立编译。standalone临时包装、原共享样式、tikz、amsmath、amssymb、ctex(fontset=none)、Noto Serif CJK SC；xelatex -interaction=nonstopmode -halt-on-error，pdftoppm -png -r 180 -singlefile。六幅最终均为单页，尺寸见figure-audit-round158.json。实际查看原图彩色、修订图彩色及二次调整后灰度联系表。最终日志grep -En 'Warning|Overfull|Underfull|Missing character|Undefined' 无匹配，仅限六幅独立包装。
- 本地Node.js实际运行 node audit_round158.js .，92项断言通过（15/13/8/11/16/29），最大归一化残差8.881784197001252e-16，容差2e-7。121检查无三点共线、三组对边交点及调和交比；122检查四个圆周点、极点极线、两切点垂直及反演乘积；123检查互反内积及实际绘制极线的端点；124检查椭圆切点与切线法向（不是椭圆半径），及切点弦；125核验六组关联及三组极线、非退化性；126从五个图源点直接构造五行六列系数矩阵，计算五阶子式、恢复全部六个系数并检查残差及对称矩阵非零行列式。部分字符串检查只验证预期构造存在，非全部TikZ指令形式验证，不替代一般数学证明。脚本提交90d49f3f8e9c9d2ebb9eff1df0cdf9ad4944c652，回读blob 056d1eebc3ee8c9704555658d0c0014f97c538c3与本地实际运行版本一致。
- git ls-remote实际退出128，Could not resolve host: github.com。第157轮CI 49207548748四个job均失败；build job 151379356977步骤为空，日志接口返回404 BlobNotFound。未取得完整工作树，未整书复编、未执行历史全量回归或完整结构审计。第125轮282页及115脚本仅为历史证据。未盲改CI工作流。
- 第141—158轮001—126连续126幅具备新视觉证据，不重算历次全书视觉覆盖率；第124—139轮内部数学复核300/300保持，非独立专家终审。本轮未提高文献核验等级。

## 下一轮
续接127—140号主图，优先恢复完整工作树与CI，继续严格实测、整书复编、逐页排版、历史全量回归、独立数学终审、语义去重及原始文献核验。
