# 《差分方程：导论与应用》（第二版）中文译稿工程

书目：*Difference Equations: An Introduction with Applications*, second edition；作者 Walter G. Kelley 与 Allan C. Peterson（原书扉页仍待与上传扫描件核对）。

与同仓库Elaydi、Mickens及Raffoul书稿采用相同私有仓库、ElegantBook 4.7、A4、XeLaTeX与六类严格质检规约。权威入口为 `main.tex`。

**当前真实状态：** 历史会话曾识别出用户提供的第二版DjVu格式文件；但本轮执行环境中并没有可可靠读取的该版次页面（当前挂载工作目录亦未找到该原件），因此不能逐页校核，也没有生成任何未经原书证实的章节正文或习题翻译。历史格式识别记录不等于当前文件已经可访问或可以解码。即使其他渠道能检索到图书简介，也不替代本版次的原页校核。

下一步在取得相同版次的可读PDF后，从扉页、目录、前言及第一章开始。数学、插图、语言、PDF与回归状态详见 `quality-check.md`。未经授权不公开译稿和原书。


## 第十二轮独立静态工程质检（2026-11-22）

本轮针对当前可访问的main.tex、ElegantBook 4.7类文件、TikZ封面和术语/质量骨架执行**15/15项Github源码静态检查通过**。新增scripts/test_kelley_second_ed_scaffold.py的15项Python标准库回归方法，并配套独立Github Actions工作流；它们没有取得实际远端Python Runner成功记录，亦没有完整XeLaTeX成品PDF视觉验收。此处\textbf{仅为排版工程检查}，并非翻译/数学真实性检查。原第二版DjVu曾在历史会话中被识别过，但当前没有可信可读的同版次原页；源页核验0页、数学二审0题，Q1—Q6不提前标通过。
