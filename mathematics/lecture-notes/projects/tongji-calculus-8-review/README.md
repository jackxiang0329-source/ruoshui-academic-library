# 同济高等数学（第八版）系统复习讲义

三千弱水杂谈 · ElegantBook 4.7 · 上下册合编 · V19.0

本项目依据同济大学数学科学学院编《高等数学》（第八版）的章节组织独立编写复习材料，不是教材原文或题库的逐字转录。原始教材解析文件不入库。模板原件、兼容类文件与许可证均保留。

- [编译成品 PDF（V19.0，200页）](gaoshu_notes.pdf)
- [LaTeX 主文件](gaoshu_notes.tex)
- [编译说明](README-讲义.txt) · [编译脚本](build.sh) · [实际编译日志](BUILD.log)
- [逐节拓展](sections/) · [深化专题](deep/) · [进阶专题](advanced/) · [既有专题及公式速查](topics/)
- [进度](progress.json) · [数学与编译质量记录](QUALITY.md) · [源文件索引](source-index.json) · [源码校验清单](SHA256SUMS)
- [符号计算校验程序](verify_math.py) · [实际测试日志](MATH-CHECK.log)

## 建设规模

12章82节、12张知识框架图。合并尚未远程同步的 V9.0 八节成果；V10.0 在下册12个此前未专项拓展的小节中新增10个理论框、24个例题模块、8个辨析框。累计专项深化61个编号小节，399个例题模块、132道训练题（沿用既有统计口径）。V11.0 源码在第7章六节替换7个既有例题模块（其中6个明显重复），新增12个例题、6个理论框及6个辨析框；按既有统计口径累计67个编号小节、404个例题模块。V12.0 新增第1章和第12章7个专项深化小节、7个理论框、14个例题模块和7个辨析框，删除2个重复例题，累计74节、416个例题模块。V13.0 新增剩余8节的8个理论框、16个例题模块及8个辨析框，删除2个重复例题；累计82节专项深化全覆盖、430个例题模块。V14.0 按新目标200页推进，新增8组跨章节综合训练、8个理论框、8个例题模块及8道独立训练（附解答），累计438个例题模块、140道训练题。V15.0 新增第2、4、6、7、9、10章的6组章内深化模块，包括6个理论框、12个例题模块、12道训练及解答、6个辨析框；累计450个例题模块、152道训练题。V16.0 新增第1、3、5、8、11、12章的6组章内深化模块，包括6个理论框、18个例题模块、12道训练及解答、6个辨析框；累计468个例题模块、164道训练题。V17.0 在第5、7、10、12章新增4组章内深化模块，包含4个理论框、8个新例题、4道训练及解答、4个辨析框，另替换第1、2章的2个重复例题；累计476个例题模块、168道训练题。V18.0 新增积分型柯西不等式与等号条件专题（1个理论框、2个新例题、1道训练及解答、1个辨析框），补全第9章 Hessian 退化首项判别，替换第12章2个重复例题并明确辛普森公式的多项式精确次数；累计478个例题模块、169道训练题。V19.0 进入定稿审校：补全两球面交集的充要条件与内切例题；补强正弦、余弦级数非一致收敛反例；删除一处仅改变常数的重复公垂线例题，累计例题模块及训练题数量维持478和169。当前正式 PDF V19.0 共200页，目标约200页。保留“三千弱水杂谈”水印。旧稿重复例题及全书独立数学终审仍待处理。

## 编译与核验

完整 TeX Live 环境执行 `bash build.sh`。使用 XeLaTeX、Biber 和 xdvipdfmx，在隔离目录编译，核对目录及书签稳定后执行 PDF 解析，再替换成品。V10.0 阶段整体命令超时，分轮执行相同流程成功。依次运行 `python verify_math.py`、`python verify_v8.py`、`python verify_v9.py`、`python verify_v10.py`（需 SymPy）；历史82项及本轮26项计算校验全部通过，详见 [本轮测试日志](V10-MATH-CHECK.log)。原始 ElegantBook 未替换，字体兼容设置在 elegantbook-local.cls 中。V10.0 历史正式成品来自本地成功编译；后续 Actions 验收见各版本记录。

## V11.0 历史源码校验

本轮独立 XeLaTeX 校样（ctexart 测试载体）6页，非正式整书；22项新增 SymPy 校验实际通过，见 [V11 测试程序](verify_v11.py) 与 [日志](V11-MATH-CHECK.log)。旧108项本轮未重跑。ElegantBook、章节框架、水印与原 PDF 均保留。V11.0 整书 GitHub Actions 实际编译通过（170页，130项回归检查通过），[构建产物](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49591964430) 已上传，但并行提交使主分支前移，保护规则跳过正式 PDF 发布。

## V12.0 历史源码校验

本轮新增22项 SymPy 校验实际通过，见 [V12 测试程序](verify_v12.py) 与 [日志](V12-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为7页，PDF 全文解析通过；修正初次编译暴露的例题环境边界错误后，末次日志无 Overfull、缺字或编译错误。旧130项已在 V11 构建中重跑通过，本轮未重新执行。V12.0 整书实际编译174页，152项回归通过；[构建产物](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49593833295) 已生成，但因后续源码更新未发布至 main。

## V13.0 历史源码校验

本轮新增29项 SymPy 校验实际通过，见 [V13 测试程序](verify_v13.py) 与 [日志](V13-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为7页，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，抽查第4页。既有152项本轮未重新执行；[V13.0 整书构建](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49595087328) 已取消，无新整书产物。校样不计入整书页数。

## V14.0 整书编译

本轮新增23项 SymPy 校验实际通过，见 [V14 测试程序](verify_v14.py) 与 [日志](V14-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为4页，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，抽查第2页。既有181项及新增23项在本次整书构建中全部重新执行通过。整书实际编译：184页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49762553625)。未逐页视觉终审，校样不计入整书页数。

## V15.0 整书编译

本轮新增34项 SymPy 校验实际通过，见 [V15 测试程序](verify_v15.py) 与 [日志](V15-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为5页，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，5页均已渲染检查。既有204项及新增34项在本次整书构建中全部重新执行通过。整书实际编译：189页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49764031230)。未逐页视觉终审，校样不计入整书页数。

## V16.0 整书编译

本轮新增26项 SymPy 校验实际通过，见 [V16 测试程序](verify_v16.py) 与 [日志](V16-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为6页，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，6页均已渲染检查。既有238项及新增26项在本次整书构建中全部重新执行通过。整书实际编译：195页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49765186425)。未逐页视觉终审，校样不计入整书页数。

## V17.0 整书编译

本轮新增29项 SymPy 校验实际通过，见 [V17 测试程序](verify_v17.py) 与 [日志](V17-MATH-CHECK.log)。独立 ctexart 测试载体经 XeLaTeX 实际编译为4页，另有1页替换例题校样，PDF 全文解析通过，未发现 Overfull、缺字或编译错误，5页均已渲染检查；修正初版孤立小标题。既有264项及新增29项在本次整书构建中全部重新执行通过。整书实际编译：198页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49766853356)。未逐页视觉终审，校样不计入整书页数。

## V18.0 整书编译

本轮新增24项 SymPy 校验实际通过，见 [V18 测试程序](verify_v18.py) 与 [日志](V18-MATH-CHECK.log)。初次验证中双曲正弦与指数形式需统一为指数表达式再作符号化简，修订校验后全部通过。独立 ctexart 测试载体经 XeLaTeX 实际编译为2页，包含积分专题与修订证明、例题的代表性校样，全文解析通过，日志无 Overfull、缺字或编译错误，2页均已渲染检查。既有293项及新增24项在本次整书构建中全部重新执行通过。整书实际编译：200页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49768319785)。未逐页视觉终审，校样不计入整书页数。

## 200页验收与发布修复

V18.0 实际整书构建已通过（200页，317项计算回归）；因公共 ElegantBook 类迁移为符号链接，旧发布保护跳过入库。[原始构建产物](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49768319785)。公共模板内容 Git 哈希与旧类一致；修正隔离构建的链接解析及 Git 对象索引。仅当所有排版输入及测试脚本与已验证提交一致、PDF 与两份日志 SHA-256 完全匹配时，才允许复用该产物发布。200页原始产物已独立核验页数、160个书签及12张章节框架图。

V18.0 正式200页 PDF 已由 [发布任务](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49770081276) 成功入库，发布提交 `1be67b794b4dcb3bbb32fb76187b1b8facfdc118`，与原始构建产物的 SHA-256 完全一致。V19.0 移除一次性产物复用步骤，保留公共模板链接解析、源码索引与并发发布保护，恢复常规全量编译。

## V19.0 整书编译

本轮19项计算校验实际通过（14项符号恒等式与5项数值见证），见 [V19 测试程序](verify_v19.py) 和 [日志](V19-MATH-CHECK.log)。新增与修订数学片段以独立 ctexart 测试载体实际 XeLaTeX 编译1页，日志无 Overfull、缺字或编译错误；非整书校样。既有317项及新增19项在本次整书构建中全部重新执行通过。整书实际编译：200页。[构建记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49771410216)。未逐页视觉终审，校样不计入整书页数。V18 原始 PDF 的200页均为 A4、均可提取文本，160个书签，未检出 Unicode 替换字符；页84、111、125、193为低文本量候选页，其中125页实际渲染确认参考解答占页偏少，删除重复例题用于改善分页，效果须待整书复编后核验。

## 版本管理

基于综合学术文库 main 正式发布提交 `1be67b794b4dcb3bbb32fb76187b1b8facfdc118` 推进 V19.0 审校源码。不新增分支，不重复存放源 ZIP 或教材原始资料。每次同步源码、编译结果、进度与质检记录。
