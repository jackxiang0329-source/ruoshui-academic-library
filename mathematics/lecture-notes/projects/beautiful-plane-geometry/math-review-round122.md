# 第122轮：垂心重合分类及三幅重点插图精修

## 基线、实质修订
基于第121轮 main.tex blob 83d074468dcdcc56dcefefb65e6d0b6178ea66b5，核对本地工作树与远端一致。第122轮代码提交 e41703b2ce1b7bcb28963024a504a6ad08218a32，以预期HEAD保护的原子提交完成；main.tex blob a27936f39ff9c1cebbeb57e38eea61c9c485c7af，catalog.json blob a7deccdeb5536d239e86dc87c3af913ffea4baa5，audit_round122.py blob 6a28147688c09033b52bb8e1a22ab8dc9fb20f87，及三幅图源的本地和远端哈希逐一相符，远端读回通过。
- 136：对任意两个共享两条给定直线的子三角形，证明垂心重合当且仅当两条公共边所在直线垂直，按0/1/2个垂直线对分别得到4/3/2个不同垂心位置，故共线直线唯一。证明以公共顶点和不同平行高线为依据，不依赖有限回归。图源quadorthocenters双面板分开反射点和垂心，并明确H1=H2。
- 159：perimetermonotonic采用K=[0,2]×[0,1.2]、x=(3.3,0.6)、L=conv(K∪{x})的精确凸包构型。p=(2,0.6)为最近点，水平方向宽度差与豪斯多夫距离均为1.3；标注K、L、p、x、δ、w_K、w_L，替换原来的纯示意椭圆图。
- 210：pedalinverse保留原几何坐标，采用同尺度双面板，分别呈现点P及其反演像Q的垂足三角形，标出延长线和外部垂足。正文图注及目录审校说明同步。
- 首次独立渲染发现TikZ具名坐标在平移作用域内未随面板移动，重新在每个scope内定义坐标；又根据预览调整标注及引线，最终三图重新实际编译和目视初核。详见figure-audit-round122.json。不把初核记作正式出版视觉终审。
- 300条定理、15章、300幅图、永久编号保持；本轮集中数学边界分类与上一轮明确的插图待办，无新增精选替换，不冒称全书语义去重完成。原始文献终审未推进。

## 实际回归与构建
- python3 audit.py --require-all-figures 实际通过，274条不同显式引用无环。
- audit_round122.py 使用Fraction精确有理数计算；首次发现测试方向集缺少无垂直线对的有效构型，补入方向(1,3)后重跑。对7种方向任取4种、每条截距-2至2的组合，排除三线共点，得到15600个有效构型，0/1/2垂直线对分别3684/10612/1304个。每构型检查不同垂心数1项、两两垂心重合充要条件6项、共线4项，合计171600项断言全部通过；有限检查不替代证明。
- 实际运行audit_identities.py以及audit_batch*.py、audit_round*.py、audit_batch*.js、audit_round*.js、verify_round*.js共112个脚本，全部退出0。
- 实际audit_figures.py --output /mnt/data/geometry122-figures --only quadorthocenters perimetermonotonic pedalinverse --render --jobs 3，三图独立单页编译、渲染成功；替换的三图属于第118轮补编图，原历史视觉记录不受影响，现行图编译证据仍覆盖300/300，沿用历史视觉记录173幅，不虚增正式视觉终审。
- 实际bash build.sh 退出0，280页A4，318条书签，1722个链接。最终main.log Overfull、Missing character、undefined references、hyperref警告均0，Underfull 6处。实际渲染第86、87、115、116、213、214页；目视复查第86、87、115、116、213页。136及210图文同页；159的陈述与证明仍跨页，需后续继续排版。未完成全书逐页验收。PDF SHA256 8a204ef54dcb78143f23cb32e0db46f14b805b75bfeb37f700e01f796ddc84f4，PDF本地交付，未上传二进制至主分支。
- GitHub Actions代码提交对应运行49106642842状态completed/failure；build、figure-render、audit、publication-figures均失败，build作业151056688328与audit作业151056688538日志接口404 BlobNotFound，根因未确认。远端CI不作通过声明。

## 下一批
优先继续精选候选组与独立数学复核，文献原文核验、045/158/159/161跨页优化，及剩余图源正式视觉终审。远端CI失败须单独排查。尚未达到正式出版门槛。
