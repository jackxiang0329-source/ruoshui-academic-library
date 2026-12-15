# 同济高等数学（第八版）系统复习讲义

三千弱水杂谈 · ElegantBook 4.7 · 上下册合编 · V13.0 源码（正式 PDF V10.0）

本项目依据同济大学数学科学学院编《高等数学》（第八版）的章节组织独立编写复习材料，不是教材原文或题库的逐字转录。原始教材解析文件不入库。模板原件、兼容类文件与许可证均保留。

- [编译成品 PDF（V10.0，169页）](gaoshu_notes.pdf)
- [LaTeX 主文件](gaoshu_notes.tex)
- [编译说明](README-讲义.txt) · [编译脚本](build.sh) · [实际编译日志](BUILD.log)
- [逐节拓展](sections/) · [深化专题](deep/) · [进阶专题](advanced/) · [既有专题及公式速查](topics/)
- [进度](progress.json) · [数学与编译质量记录](QUALITY.md) · [源文件索引](source-index.json) · [源码校验清单](SHA256SUMS)
- [符号计算校验程序](verify_math.py) · [实际测试日志](MATH-CHECK.log)

## 建设规模

12章82节、12张知识框架图。合并尚未远程同步的 V9.0 八节成果；V10.0 在下册12个此前未专项拓展的小节中新增10个理论框、24个例题模块、8个辨析框。累计专项深化61个编号小节，399个例题模块、132道训练题（沿用既有统计口径）。V11.0 源码在第7章六节替换7个既有例题模块（其中6个明显重复），新增12个例题、6个理论框及6个辨析框；按既有统计口径累计67个编号小节、404个例题模块。V12.0 新增第1章和第12章7个专项深化小节、7个理论框、14个例题模块和7个辨析框，删除2个重复例题，累计74节、416个例题模块。V13.0 新增剩余8节的8个理论框、16个例题模块及8个辨析框，删除2个重复例题；累计82节专项深化全覆盖、430个例题模块。正式 PDF 仍为 V10.0 的169页，目标约300页。保留“三千弱水杂谈”水印。旧稿重复例题及全书独立数学终审仍待处理。

## 编译与核验

完整 TeX Live 环境执行 `bash build.sh`。使用 XeLaTeX、Biber 和 xdvipdfmx，在隔离目录编译，核对目录及书签稳定后执行 PDF 解析，再替换成品。本轮整体命令超时，分轮执行相同流程成功。依次运行 `python verify_math.py`、`python verify_v8.py`、`python verify_v9.py`、`python verify_v10.py`（需 SymPy）；历史82项及本轮26项计算校验全部通过，详见 [本轮测试日志](V10-MATH-CHECK.log)。原始 ElegantBook 未替换，字体兼容设置在 elegantbook-local.cls 中。当前成品来自本地实际成功编译；GitHub Actions 尚未运行。

## V11.0 历史源码校验

本轮独立 XeLaTeX 校样（ctexart 测试载体）6页，非正式整书；22项新增 SymPy 校验实际通过，见 [V11 测试程序](verify_v11.py) 与 [日志](V11-MATH-CHECK.log)。旧108项本轮未重跑。ElegantBook、章节框架、水印与原 PDF 均保留。V11.0 整书 GitHub Actions 实际编译通过（170页，130项回归检查通过），[构建产物](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49591964430) 已上传，但并行提交使主分支前移，保护规则跳过正式 PDF 发布。

## V12.0 历史源码校验

本轮新增22项 SymPy 校验实际通过，见 [V12 测试程序](verify_v12.py) 与 [日志](V12-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为7页，PDF 全文解析通过；修正初次编译暴露的例题环境边界错误后，末次日志无 Overfull、缺字或编译错误。旧130项已在 V11 构建中重跑通过，本轮未重新执行。该阶段的整书构建记录另见 Actions，校样不计入整书页数。

## V13.0 待整书编译

本轮新增29项 SymPy 校验实际通过，见 [V13 测试程序](verify_v13.py) 与 [日志](V13-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为7页，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，抽查第4页。既有152项本轮未重新执行。全书构建与正式 PDF 发布尚待验收，校样不计入整书页数。

## 版本管理

基于综合学术文库 main 提交 `454ba8d76a9ee03cd378dfae194d40013fd135fd` 推进 V13.0 源码。不新增分支，不重复存放源 ZIP 或教材原始资料。每次同步源码、编译结果、进度与质检记录。
