# 第157轮：113—120纳格尔线、等动力点、反演及莫比乌斯变换主图精修

## 基线
第156轮六幅最终图、脚本、台账、报告、README和质检规范均已回读确认入库。读取第156轮README、质检规范、报告、目录、依赖索引、出版检查表、正文及共享样式。正文8552b394168f922aa7e176546c13dbf8a91beb86、目录df40aa009693bb5aad24308046b8b11c20ace2c3、依赖b38f98712ba797e833fa91eaefa0f8af2198c7b0、共享样式fa41999ee2cb2dabe7006e95721bbe1a7c8a0331保持不变。八幅原图及共享样式本地git hash-object与远端逐一一致。

|编号|处理|最终blob|
|---|---|---|
|113|强化劈线，补纳格尔线分点比例|a24444413b629731f294c7c5cb0038da1ef0382a|
|114|区分内切圆与中位三角形，补四点距离比|0a1f58b5cae8e78c3819e7818544df93b2e71ba7|
|115|补内切圆切点半径和垂直标记|cbe0562b2d79a696b7696fdc1eed154312dcabc4|
|116|区分四圆线型，加深公共根轴与标签|5c41d01eb84e9118188c6d301114c2a2cf165edc|
|117|去除重复射线，新增像三角形三倍放大及等边刻线|2fd0446f114f9025c2ecded8ddc83f22537c5bb4|
|118|区分整条像直线与像线段，补距离相加公式|ced627434e1de12b6961193c820a8089b884baaf|
|119|改变第二割线，构造非等长平行弦并补平行标记|9b6009d9b3aa7aefc0e3f353229a9ce327e73275|
|120|明确T(2)=∞，增加普通圆映为虚轴的实例及公式|b85374e448614d1669c8d4971982d5ab523d9f45|

八幅修订提交main，返回blob与本地最终实编译版本一致。

## 实际验收
- 本地两次运行 bash compile.sh nagelline spieker orthicinc isodynamic isodynamicinv ptolemyconverse reim mobius，分别编译原图及修订图。standalone临时包装、原共享样式、tikz、amsmath、amssymb、ctex(fontset=none)、Noto Serif CJK SC；xelatex -interaction=nonstopmode -halt-on-error，pdftoppm -png -r 180 -singlefile。八幅最终均为单页，尺寸见figure-audit-round157.json。实际查看原版彩色及最终彩色、灰度联系表。最终日志grep -En 'Warning|Overfull|Underfull|Missing character|Undefined' 无匹配，仅限八幅独立包装。
- 本地Node.js实际运行 node audit_round157.js .，208项断言通过（20/38/23/31/24/18/15/39），最大归一化残差5.000000080634948e-9，容差2e-7。脚本解析图源数字、分数及根式；检查纳格尔点权重和三条劈线、施皮克中心及两内切圆、垂心与垂足三角形内切圆、等动力点三个距离比圆及外接圆正交、两点互为反演像、三倍放大等边像三角形、托勒密等式及像点顺序、赖姆非对称构型共线共圆及非等长平行弦、莫比乌斯归一化及圆映为虚轴。120的有限采样仅作构型回归，不替代一般证明；新加例中圆|z-1|=1（除z=2外）满足Re(z/(2-z))=0，极点z=2映为无穷远点。部分动态构造依图源重算并核对必要字符串，非全部TikZ指令形式验证。脚本提交b8f8f3baf1c8291bcab9e146c57dcbc1307deaa2，回读blob 94c22cc4b6a98e665b4a595df52831bde89fdc74与本地实际运行版本一致。
- git ls-remote实际退出128，Could not resolve host: github.com。第156轮CI 49206371156、49206376463均失败；前者四个job均失败，build job 151375593191步骤为空，日志接口返回404 BlobNotFound。未取得完整工作树，未整书复编、未执行历史全量回归或完整结构审计。第125轮282页及115脚本仅为历史证据。未盲改CI工作流。
- 第141—157轮001—120连续120幅具备新视觉证据，不重算历次全书视觉覆盖率；第124—139轮内部数学复核300/300保持，非独立专家终审。本轮未提高文献核验等级。

## 下一轮
续接121—140号主图，优先恢复完整工作树与CI，继续严格实测、整书复编、逐页排版、历史全量回归、独立数学终审、语义去重及原始文献核验。
