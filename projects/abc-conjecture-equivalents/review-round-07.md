# 严格审校第七轮：实际构建诊断（尚未完成全书PDF验收）

## 可复现的组件测试
在临时隔离的验证环境中使用 XeTeX 0.999996（TeX Live 2025/dev/Debian）、Biber 2.20、latexmk，以标准 book 类、ctex、fontspec、TikZ、hyperref、BibLaTeX 组成4页 A4 样例。复制主稿的封面坐标、内页水印、专题引用宏、中文字体配置及两项书目；不使用仓库完整 ElegantBook 类或100条正文。首次编译成功，检查封面图像、PDF中文文字提取及字体嵌入。发现中文等宽族未指定及专题间距命令引发PDF书签警告。另强制测试原Fandol回退，复现 fontspec Error: The font "FandolSong-Regular" cannot be found；显式指定 .otf 文件名后成功编译4页。最终以修改后的 Noto 首选及 Fandol 回退配置再次执行 latexmk -gg -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder，实际生成4页样例；最终日志 grep Warning/Overfull/Missing character 无匹配，pdftotext 可提取书名、署名和参考文献。Noto TTC 在此环境中 pdffonts 报告 jp 内部字体名，不能仅凭字体族请求名认证简体字形；Fandol样例虽嵌入字体但 pdffonts 的 unicode 列为no，完整文档仍需核查。这些样例只用于临时验证，不是书稿正式PDF，未上传样例产物。

## 仓库修复
- 主稿提交 14f7590b29374c74013d5cf6233706ba0f0ef51d：显式中文等宽字体、Fandol各字重的 .otf 文件名、通过 texorpdfstring 处理标题间距。
- 新增 build.sh：预检模板、TeX依赖、字体、两份审计脚本；实际调用 XeLaTeX/Biber；记录完整构建日志、PDF元数据、字体和提取文本，检查最终引用及缺字错误。
- 工作流提交 70465e9aae6c6dadb4f4fbae3b75dc8779885278：明确字体包，留存安装及审计日志、构建日志、文献后端日志和PDF产物（如存在）；不是已执行成功的证明。
- 远端回读验证100专题、10章、19个书目键均使用、44对正反向段落及88条登记依赖见证，源版本同步。数学内容无新增结论。

## 真实远端构建阻塞
旧运行 48501342464：audit 与 compile 均 failure；两个任务步骤详情为空，日志下载 404 BlobNotFound，产物列表为空。
新运行 48502289256：audit 148999292945、compile 148999293214 均 failure；steps/logs_url 均未返回，日志接口再次404 BlobNotFound，产物列表为空。
当前隔离环境可运行TeX，但访问github.com的git ls-remote返回 Could not resolve host；连接器能读取源码文本，不提供可直接检出的仓库目录。因此未实际编译完整ElegantBook主稿，无法定位GitHub失败究竟发生在哪一步，也无法确认全书PDF页数、100专题的排版、书签、公式溢出、全部中文字体或逐页视觉验收。不得把4页组件样例当成全书产物。

## 实际构建方式
在有仓库访问权限的环境检出主分支后，运行 bash projects/abc-conjecture-equivalents/build.sh。或者通过Actions触发ABC equivalents XeLaTeX工作流，检查安装、审计、编译步骤及诊断产物。若GitHub网页也没有任务步骤和日志，需检查运行器/Actions服务或权限；目前不能断言账户额度或服务故障。实际PDF取得后才能开展逐页检查与第八轮最终验收。
