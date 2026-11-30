# 数学分析精选习题全解（上下册）

据薛春华、徐森林编，清华大学出版社，上册 2009 年（ISBN 978-7-302-21065-8），下册 2010 年（ISBN 978-7-302-21496-0）。用户提供的两册扫描 PDF 分别为 407、442 页；本项目保留原题号，题面重述、独立解析，不宣称逐字复刻或全书完成。

- [上册主稿](upper/main.tex) · [第 1 章](ch01.tex) · [第 2 章](ch02.tex) · [第 3 章](ch03.tex) · [第 4 章](ch04.tex) · [第 5 章](ch05.tex) · [第 6 章](ch06.tex) · [第 7 章](ch07.tex) · [第 8 章](ch08.tex) · [第 9 章](ch09.tex)
- [下册主稿](lower/main.tex) · [第 10 章](ch10.tex) · [第 11 章](ch11.tex) · [第 12 章](ch12.tex) · [第 13 章](ch13.tex) · [第 14 章](ch14.tex) · [第 15 章](ch15.tex) · [第 16 章](ch16.tex)
- [进度](PROGRESS.md) · [勘误](ERRATA.md) · [逐题审查记录](qa/source-map.tsv)

## 编译

复用仓库 ElegantBook 4.7、lecture-notes/layout.tex 与 common/cover.pdf。在仓库根目录执行 make selected-exercises-upper 或 make selected-exercises-lower。需要 XeLaTeX、latexmk 及仓库既有模板依赖；实际 ElegantBook 编译验收仍待完成。

## 范围

原书上册第 1--9 章（数列极限至多元微分学应用），下册第 10--16 章（多重积分至 Fourier 分析）。累计录入 755 个原书一级题号（上册 407、下册 348），具体题号和缺口见进度与来源索引；现有扫描可核验的题目已全部录入，仅缺第12、37题，尚待原书缺失页。不将扫描原件提交仓库。

## 审校与复现

运行 `make selected-exercises-check` 进行结构检查，运行 `make selected-exercises-verify` 在检查通过后编译两册。详见 [第三十二批审校记录](qa/REVIEW-HISTORY.md#review-032)。静态检查不等同于数学终审或实际编译成功。

数学复审进度：755/755（上册现有407题、下册348题，全部现有题目第二轮复审完成；原题12、37仍缺）。见 [第三十三批审校报告](qa/REVIEW-HISTORY.md#review-033)、[第三十四批审校报告](qa/REVIEW-HISTORY.md#review-034)、[第三十五批审校报告](qa/REVIEW-HISTORY.md#review-035)、[第三十六批审校报告](qa/REVIEW-HISTORY.md#review-036)、[第三十七批审校报告](qa/REVIEW-HISTORY.md#review-037)、[第三十八批审校报告](qa/REVIEW-HISTORY.md#review-038)、[第三十九批审校报告](qa/REVIEW-HISTORY.md#review-039)、[第四十批审校报告](qa/REVIEW-HISTORY.md#review-040)。来源索引的 second_pass 表示现有题解的第二轮数学审查，并非最终验收。

第四十一批：全工程静态交叉检查与验收门槛完善，见 [审校报告](qa/REVIEW-HISTORY.md#review-041)。使用 `python3 books/selected-exercises-solutions/qa/check_source.py --require-second-pass` 检查第二轮复审状态及结构；仍须执行实际双册编译。

新增仓库 GitHub Actions 双册编译工作流 `.github/workflows/selected-exercises-verify.yml`：相关源码推送触发，也可手动运行；分别构建两册、保留日志，双册均成功时上传 PDF 工件。工作流定义本身不等于运行成功；须查阅实际运行日志后才可更新 build_review。
