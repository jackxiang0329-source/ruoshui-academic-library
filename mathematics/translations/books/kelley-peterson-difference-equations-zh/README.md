# 《差分方程：导论与应用》（第二版）中文译稿工程

书目：*Difference Equations: An Introduction with Applications*, second edition；作者 Walter G. Kelley 与 Allan C. Peterson（原书扉页仍待与上传扫描件核对）。

与同仓库Elaydi、Mickens及Raffoul书稿采用相同私有仓库、ElegantBook 4.7、A4、XeLaTeX与六类严格质检规约。权威入口为 `main.tex`。

**当前真实状态：** 历史会话曾识别出用户提供的第二版DjVu格式文件；但本轮执行环境中并没有可可靠读取的该版次页面（当前挂载工作目录亦未找到该原件），因此不能逐页校核，也没有生成任何未经原书证实的章节正文或习题翻译。历史格式识别记录不等于当前文件已经可访问或可以解码。即使其他渠道能检索到图书简介，也不替代本版次的原页校核。

下一步在取得相同版次的可读PDF后，从扉页、目录、前言及第一章开始。数学、插图、语言、PDF与回归状态详见 `quality-check.md`。未经授权不公开译稿和原书。


## 第十二轮独立静态工程质检（2026-11-22）

本轮针对当前可访问的main.tex、ElegantBook 4.7类文件、TikZ封面和术语/质量骨架执行**15/15项Github源码静态检查通过**。新增scripts/test_kelley_second_ed_scaffold.py的15项Python标准库回归方法，并配套独立Github Actions工作流；它们没有取得实际远端Python Runner成功记录，亦没有完整XeLaTeX成品PDF视觉验收。此处\textbf{仅为排版工程检查}，并非翻译/数学真实性检查。原第二版DjVu曾在历史会话中被识别过，但当前没有可信可读的同版次原页；源页核验0页、数学二审0题，Q1—Q6不提前标通过。

## 第21轮：出版社与作者的第二版权威来源已定位（仅Q0来源校验）

已从Elsevier/Academic Press书目交叉核对第二版的英文书名、两位作者与10/13位ISBN（012403330X / 9780124033306）；还找到本书作者Allan C. Peterson的大学官方主页及其列出的第二版“Errata、important Correction、Additional Exercises and Answers”三个原作者资料入口、官方第二版样章/目录网页。详见qa/2026-11-22-official-second-ed-sources-round21.md。

**严格分清：** 作者主页搜索索引能证明这几个权威资源链接被列出，但实际勘误文件、数学内容和第二版样章PDF还未成功打开；不得冒充已查阅或已校正相关页公式。此轮新增scripts/test_kelley_second_ed_official_sources.py（12个仅用于书目与来源登记的Python unittest方法定义）并加入独立GitHub Actions；既有15项依旧只算模板工程。故本书现累计27个**工程/书目方法定义**，而Q1可靠正文原页0、Q2原数学题0、Q3原图0不变；没有真实27/27 Runner通过凭证或整书XeLaTeX/PDF验收。

## 第22轮Q0严格来源过滤（不计数学译文）

官方第二版产品页显示May 5, 2000，已更正上次来源报告误写的2000-06-16；作者书目2001仍需以版权页为准。同作者另书The Theory of Differential Equations的2016年勘误已明确禁止混入本书Difference Equations: An Introduction with Applications。详见qa/2026-11-22-official-second-ed-sources-round21.md新增附录。

书目与工程测试：原模板15方法定义＋官方来源/错书排除脚本20方法定义＝35项**非数学正文**方法定义，不等于35道数学题。没有取得作者更正文件本体或样章PDF正文，可信原版Q1=0、原题Q2=0、原图Q3=0，整书PDF、CI仍未验收。

## 第24轮：作者官网样章防混淆（未新增数学原页）

真实查看PDF https://www.math.unl.edu/~apeterson1/sample_book.pdf 的首页，确认书名是Dynamic Equations on Time Scales、作者Martin Bohner与Allan Peterson，非Kelley–Peterson Difference Equations第二版，已严格排除。独立来源报告见qa/2026-11-22-strict-qa-round24.md。该书数学原版Q1=0页、Q2=0题、Q3=0图；来源脚本新增6项，当前26项，加排版骨架15项共41个**非数学方法定义**，未取得真实Runner通过或正确同版原PDF正文。


## 2026-11-22 第25轮同版来源真实性关卡

新版独立来源登记见仓库qa/kelley-second-ed-source-provenance.json，书内严审见qa/2026-11-22-strict-qa-round25.md；GitHub Actions增加scripts/audit_kelley_second_ed_source_provenance.py检查，核实作者/书名/第二版/ISBN及与Bohner–Peterson错误样章、另一本Kelley–Peterson微分方程勘误的隔离。正确第二版的数学原文仍未能读到，Q1=0同版数学原页、Q2=0原数学题、Q3=0源图；当前41个方法定义均是15个工程与26个书目来源检查，不计入数学题数量。新增来源脚本不添加unittest方法数，也没有真实Runner日志或整书XeLaTeX/PDF验收。

