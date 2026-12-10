# 第七轮续审：公式全集、书目与独立运行器诊断

## 实际通过的组件测试
从当前主稿（blob 496efad55ebcafea5b2def418e9e1222fdfe3c7f）提取1325处公式表达，去重后为863个行内公式与82个行间公式。以Unicode码点FNV-1a 32位校验值核对提取数据在隔离TeX环境中与远端一致：行内746cb132、行间a0b9eec2（各组以NUL分隔）。这只是传输一致性校验而非密码学签名。使用标准book类、11pt、A4、左右20mm、CTeX/Fandol、amsmath、amssymb、mathtools实际运行XeLaTeX：全部82个行间公式生成3页，863个行内公式生成17页，退出成功；日志指定的超宽、缺字和错误模式无匹配。行内按独立盒测量，不能据此保证整段正文的换行。数学真值不由排版测试保证。
完整19项 references.bib（blob 7cb667a620ebd5375d4338ef2dfa7b722662c2de，FNV32 e4d4f442）独立使用book/CTeX及BibLaTeX numeric样式，以latexmk/XeLaTeX/Biber生成2页PDF、19个bbl条目，最终日志指定警告、超宽、缺字模式及Biber WARN/ERROR无匹配。参考文献样例页面经过图像检查与文字提取；Fandol嵌入字体，但Unicode映射列并非全部yes，完整书稿的字体可检索性仍待验收。不是正式ElegantBook正文。
新增 audit_components.py（提交225db05dbc9db968b42fbd6946bbd2ba2f9392b8），封装等价组件测试；本轮手工转移的公式、书目已实际执行独立命令，仓库脚本提取规则远端复核产生同样的数量及校验值，脚本端到端运行尚待仓库可检出环境验证。

## GitHub 运行器独立探针
新增仅在本工作流文件变更或手动触发时运行的 ABC runner probe。无checkout、无TeX、无第三方action，无仓库读写权限需求；只执行printf和uname。
提交2a7818aafdfdc430beb2e73618eeed2135488157对应运行48503996036，runner-only任务149005095559返回completed/failure，steps和logs_url均为null，下载日志再次404 BlobNotFound。
因此失败不限于书稿构建工作流；不能确认命令是否实际开始执行，也不能据此断定GitHub服务、账户额度、权限或运行器的具体根因。避免无意义地反复触发重型TeX构建。

## 单文件离线入口
portable/abc-portable.tex（提交b9cc972d7431ee7c2821174dbb83ac5820311ce0）内嵌原始ElegantBook类、完整19项书目和全部100专题主稿。远端回读逐块比较一致，除必要的首行和文件终止换行处理外未重写原稿。请下载至空目录，执行 latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error abc-portable.tex；filecontents*在编译时释放类与书目，避免已有同名文件造成版本混用。该入口尚未实际编译，后续应随主稿更新重新生成，不是正式PDF。

## 剩余阻塞
私有仓库的完整源码可由连接器读取，但当前隔离TeX环境无法通过Git网络直接检出。组件测试通过不等于全书联编通过。若需在本对话中执行真实全书联编，可将单文件离线入口下载后作为附件上传，使隔离环境获得完整原件。第七轮全书编译及逐页验收、第八轮最终定稿保持未完成。原始文献待核与独立专家审校也未完成。
