# 第七轮全书实际编译验收（2026-12-10）

## 已获得全书 PDF
用户提供此前生成的 abc-portable.tex，隔离 TeX 环境直接提取三个内嵌原件。Git blob SHA 与仓库一致：main.tex（496efad55ebcafea5b2def418e9e1222fdfe3c7f）、references.bib（7cb667a620ebd5375d4338ef2dfa7b722662c2de）、elegantbook.cls（53b8cc06cca83a24c131ea1f5b35b804d2ce3ca2，单文件封装补了末尾换行）。原版 ElegantBook 类联编，未改用替代文档类。XeTeX 0.999996 / TeX Live 2025 dev Debian、Biber 2.20。先实际编译40页，发现一处13.89pt超宽和一处Underfull。修订061的两个局部定义为 aligned 行间公式、039的导子界独立成行，稍微收紧节标题与目录字号，目录之后恢复青灰链接颜色，Debian/Ubuntu Noto TTC 显式指定简体面索引2、等宽面索引7。未改变数学命题。Noto TTC 的共享 CFF 内部名称显示 jp，但字体集合第2面经字体名称表核验为 SC；不能只凭 PDF 内部字体名判断字形。没有分发字体文件。

## 复编译与检查
执行 latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex 成功；38页 A4、467747字节；末轮 main.log 检查 Warning、Overfull、Underfull、Missing character、Error 无匹配，main.blg 的 WARN/ERROR 无匹配。19条 bbl 文献。
PDF：113个书签（100个专题），全部目标页合法；510个内部命名链接逐项解析、0个无效目标，30个外部 URI 链接（未逐个联网验证）；173个命名目标均落在有效页；23种字体条目全部嵌入、子集化且有Unicode映射（pdffonts）；无空白页。38页渲染为PNG，四张缩略图总览检查封面、3页目录、章节起止、正文公式位置、水印及2页文献；未见明显裁切、重叠或孤立几行成页。此为逐页缩略图检查，不等于每个字符的高倍率人工校样。PDF SHA256 d896c70b0d959d903fd4e318b43afa6af6027048a9b76fbe3d309f3a53ca0dfe。
修订后主稿的本地 Git blob 为 f9ce3c0c03944f7004ff3c3ed3eddaae16ddb3fa，与远端提交 5c00fc6b53bfd965fc0e4a05993a4ad6683abf79 返回值及回读值完全一致。单文件源码已更新；章节映射与证明依赖源版本同步。再次核对100专题和88条人工登记的双向见证。远端 Actions 的运行器阻塞并未据此解决；完整PDF在本次对话提供，二进制未上传GitHub。原件未核的文献与独立专家数学终审仍未完成，不称出版最终定稿。
