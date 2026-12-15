# 同济高等数学（第八版）系统复习讲义

三千弱水杂谈 · ElegantBook 4.7 · 上下册合编 · V8.0

本项目依据同济大学数学科学学院编《高等数学》（第八版）的章节组织独立编写复习材料，不是教材原文或题库的逐字转录。原始教材解析文件不入库。模板原件、兼容类文件与许可证均保留。

- [编译成品 PDF（162页）](gaoshu_notes.pdf)
- [LaTeX 主文件](gaoshu_notes.tex)
- [编译说明](README-讲义.txt) · [编译脚本](build.sh) · [实际编译日志](BUILD.log)
- [逐节拓展](sections/) · [深化专题](deep/) · [进阶专题](advanced/) · [既有专题及公式速查](topics/)
- [进度](progress.json) · [数学与编译质量记录](QUALITY.md) · [源文件索引](source-index.json) · [源码校验清单](SHA256SUMS)
- [符号计算校验程序](verify_math.py) · [实际测试日志](MATH-CHECK.log)

## 建设规模

12章82节、12张知识框架图。V8.0 在此前尚未逐节拓展的12个小节中补入9个理论框、14个例题模块和9个易错辨析框；V7与V8累计深化41个不同编号小节，例题模块累计363个、自测与训练题132道。当前162页，目标约300页。保留“三千弱水杂谈”水印。旧稿重复例题仍需系统审查，全书独立数学终审未完成。

## 编译与核验

完整 TeX Live 环境执行 `bash build.sh`。使用 XeLaTeX、Biber 和 xdvipdfmx，在隔离目录编译，核对目录及书签稳定后执行 PDF 解析，再替换成品。可用 `python verify_math.py` 复核本轮41项符号计算（需 SymPy）。新增计算可用 `python verify_v8.py` 复核（[日志](V8-MATH-CHECK.log)）；20项本轮检查与41项既有检查通过。原始 ElegantBook 未替换，字体兼容设置在 elegantbook-local.cls 中。当前成品来自本地实际成功编译；GitHub Actions 尚未运行。

## 版本管理

基于综合学术文库 main 的 最新提交 `d9c9f978cb24565f864f7403d020d09695a30c89`（讲义 V7.0） 推进。不新增分支，不重复存放源 ZIP 或教材原始资料。每次同步源码、编译结果、进度与质检记录。
