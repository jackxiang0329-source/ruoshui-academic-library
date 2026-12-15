# 同济高等数学（第八版）系统复习讲义

三千弱水杂谈 · ElegantBook 4.7 · 上下册合编 · V10.0

本项目依据同济大学数学科学学院编《高等数学》（第八版）的章节组织独立编写复习材料，不是教材原文或题库的逐字转录。原始教材解析文件不入库。模板原件、兼容类文件与许可证均保留。

- [编译成品 PDF（169页）](gaoshu_notes.pdf)
- [LaTeX 主文件](gaoshu_notes.tex)
- [编译说明](README-讲义.txt) · [编译脚本](build.sh) · [实际编译日志](BUILD.log)
- [逐节拓展](sections/) · [深化专题](deep/) · [进阶专题](advanced/) · [既有专题及公式速查](topics/)
- [进度](progress.json) · [数学与编译质量记录](QUALITY.md) · [源文件索引](source-index.json) · [源码校验清单](SHA256SUMS)
- [符号计算校验程序](verify_math.py) · [实际测试日志](MATH-CHECK.log)

## 建设规模

12章82节、12张知识框架图。合并尚未远程同步的 V9.0 八节成果；V10.0 在下册12个此前未专项拓展的小节中新增10个理论框、24个例题模块、8个辨析框。累计专项深化61个编号小节，399个例题模块、132道训练题（沿用既有统计口径）。当前169页，目标约300页。保留“三千弱水杂谈”水印。旧稿重复例题及全书独立数学终审仍待处理。

## 编译与核验

完整 TeX Live 环境执行 `bash build.sh`。使用 XeLaTeX、Biber 和 xdvipdfmx，在隔离目录编译，核对目录及书签稳定后执行 PDF 解析，再替换成品。本轮整体命令超时，分轮执行相同流程成功。依次运行 `python verify_math.py`、`python verify_v8.py`、`python verify_v9.py`、`python verify_v10.py`（需 SymPy）；历史82项及本轮26项计算校验全部通过，详见 [本轮测试日志](V10-MATH-CHECK.log)。原始 ElegantBook 未替换，字体兼容设置在 elegantbook-local.cls 中。当前成品来自本地实际成功编译；GitHub Actions 尚未运行。

## 版本管理

基于综合学术文库 main 的 最新提交 `42002a4871bf7928ecfc1108f81308d904b1dd13`（讲义 V8.0，合并本地 V9.0 增量） 推进。不新增分支，不重复存放源 ZIP 或教材原始资料。每次同步源码、编译结果、进度与质检记录。
