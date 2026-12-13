# 第121轮：158/161内容重组与凸集投影定理

## 实质修订与版本
基线 main.tex blob f32d09e50bf30f304b06f7feac1d8eb3ab63e2d0；本地与远端一致。代码提交 2106588773ed1bc3ce41f38db5e9b9491b259190，最终正文 blob 83d074468dcdcc56dcefefb65e6d0b6178ea66b5，目录 ac259b011d40b0c631c2197138232f2c58134266，依赖 b38f98712ba797e833fa91eaefa0f8af2198c7b0。七个修改及新增文件按本地哈希核对，原子提交、远端回读一致。
- 158/161：原158多边形平行体公式是161一般公式的特例及证明基础，同时含具有独立价值的最近点投影定理。将原多边形法锥分解及3-4-5三角形实例完整迁入161，158重新定位为闭凸集最近点投影与严格分离定理，补证残差联合非扩张与半距离平方的可微性和梯度。原正文及图源归档 archive/round121-158-steinerparallel.tex、archive/round121-steinerparallel-figure.tex。159的最近点引用仍指158，161的变分判据引用仍指158；166的面积公式引用由158迁至161。正文、目录、永久编号索引及依赖表同步，保持300条、15章、300幅图。独立数学推导，未开展本条原始文献终审，不冒称新发现。
- 新158图 convexprojection.tex 独立编译及渲染，尺寸170.62×173.2 pt；移动标注避免与线条相叠，完成目视初核。旧steinerparallel从正文图源移出，已归档。
- CI Python匹配增加 audit_round*.py，补齐原漏掉的 audit_round105.py；此为明确的覆盖缺陷，不能据此认定历史CI失败的根因。

## 实际验收
- python3 audit.py --require-all-figures 通过，300条、15章、300图、274条不同显式引用，无环。
- 实际运行 audit_identities.py、41个 audit_batch*.py、1个 audit_round*.py、32个 audit_batch*.js、29个 audit_round*.js、7个 verify_round*.js，总计111个脚本，全部退出0。相较第120轮清单增加 audit_round105.py 及 verify_round121.js。本轮新脚本对25个闭矩形（含线段和单点）、每个81个整数点，检查投影变分条件、联合非扩张、残差非扩张及距离平方差界，共828225项精确整数断言通过。有限检查不能代替一般证明。
- 实际 audit_figures.py --output /mnt/data/geometry121-figures --only convexprojection --render --jobs 1，1/1独立编译、渲染成功；修订标签后复编、目视复查。与第108轮聚合历史证据、第118轮64图报告、第120轮2图报告及本轮报告逐图匹配当前源和共享样式哈希：235+62+2+1=300个不同现行图源具编译证据；历史视觉记录173幅（旧158图已替换）；不增加出版视觉终审数量。
- 实际 bash build.sh 退出0，280页A4，318条书签、1722个链接；最终main.log超宽、缺字、未定义引用及hyperref警告均0，Underfull 6处。渲染检查PDF第212、213、216、217页，158陈述与证明跨页、161配图在下一页，尚需优化；未完成逐页视觉终审。PDF SHA256 ae716606cb3725ee21b38eed448086b01e81e5c5f68bd12296a46e4456d3a937，PDF本地交付，未上传二进制到主分支。
- 代码提交对应CI 49105600482 实际 completed/failure，build、figure-render、publication-figures、audit四个作业失败；build 151053373516 和 audit 151053373694 日志下载404 BlobNotFound，根因尚不能确定。新增Python匹配尚未取得远端成功证据。

## 下一轮
继续精选候选、数学漏洞、原始文献及136/159/210图形可读性；同时处理158/161与045图文跨页、CI根因。全书数学独立终审、文献、逐页视觉及远端CI尚未通过，不标记正式出版。
