# Misiewicz 中文研读译稿｜出版前源码与远端构建预检 07

检查日期：2026-10-26。**本报告是六轮质检及专项二审01—06之后的构建前专项检查，不等于XeLaTeX实编译，更不等于PDF视觉终审。**

## 一、检查基线

仓库：jackxiang0329-source/math_tran，直接以main为准。

本轮操作前从main回读：
- qa/round-1.md—round-6.md；
- qa/post-round-6-math-01.md—06.md；
- qa/github-actions-build-runbook.md；
- quality-check.md、progress.md；
- main.tex、tools/check_translation.py、.github/workflows/build-misiewicz-probability-zh.yml；
- ElegantBook项目类文件与封面源码。

此前数学六轮和专项二审已经针对用户上传的210页英文原著PDF完成分章节重点对照；**本轮不是新的数学定义、定理或习题原文校勘**，所以没有新增“已逐式对照英文原著”的虚构结果。本次工作的验收目标是发现可静态确认的LaTeX源码缺陷并排查CI环境。

## 二、86份TeX源码远端静态词法预检

通过GitHub仓库树及逐文件fetch读取：
- 本书目录共86份以 .tex 结尾的文件（章节、习题、书末、图形、封面、main.tex）；
- 分8批远端静态扫描全部86份；
- 对每份文件检查TeX非转义花括号开闭计数及负深度、未转义$的奇偶性、begin/end环境的后进先出嵌套匹配。单行%注释进行了基础剥离。
- 本轮**未在86份源文件中发现上述三类明显词法不配对**。
- main.tex存在82个直接input指令，已依据同一GitHub main树验证：82个目标文件全部存在、无重复引用；ElegantBook类文件和cover-design.tex亦存在。

此结果**不等于TeX语义正确**，也无法发现未定义命令、缺字体、字体授权、宏展开错误、依赖包缺失、Overfull hbox、目录/索引错页及PDF视觉错误。扫描没有运行任何本地PDF构建任务，也没有声称GitHub上的Python检查已经实际执行。

## 三、已修复的明确类文件缺陷

检查仓库自带ElegantBook 4.7类文件时确认：
原class将以下命令置于 \AtBeginDocument 钩子中：

    \RequirePackage[flushmargin,stable]{footmisc}

而 \RequirePackage 是导言区加载命令，不应待 \begin{document} 后执行。
这存在触发“Can be used only in preamble”错误的风险。

处理：将唯一一次 footmisc 加载移到导言区，原钩子内只保留三个长度赋值。没有修改正文的其他数学宏包或文档选项。

- 源文件：elegantbook.cls
- GitHub提交SHA：ad2946d16f2187cb0dd0f732926556e984dd5e3e
- GitHub提交后blob：1d71d5680dd2f3558d0d9e7b3495b0fa9a539f41

这是**有源码依据的潜在运行时错误修复**；当前没有XeLaTeX成功日志，故尚不能证明该修复已消除所有实际编译错误。

## 四、增强源码静态检查能力

仓库原工具 tools/check_translation.py 仅检查输入文件、总体环境数量、标签重复、习题编号等；它此前没有逐文件检查数学美元符号/花括号以及环境嵌套。

处理：
1. 在静态检查器中补充对转义百分号的识别与行内注释剥离；
2. 加入保守的逐文件扫描：跳过TeX控制序列、检查非转义花括号与美元符号，以及begin/end环境嵌套；
3. 扫描main.tex、cover-design.tex、chapters/**/*.tex与figures/**/*.tex；
4. 保留已有输入链、编号、索引及参考文献静态检查。

- 源文件：tools/check_translation.py
- GitHub提交SHA：8db9f0798d7f4a994d22831f3c5819a43fda193f
- GitHub提交后blob：a3d6ef2831314bddd78e8ae6bbfaa81b1cd9f765

新增预检**尚未由GitHub Runner真实执行**；目前确认的是脚本源码存在及本轮另行执行的GitHub源文本静态扫描。脚本不应被称为XeLaTeX或数学定理证明检验。

## 五、最新远端Actions/作业核验

通过GitHub仓库级Actions run API，而非PR限定检索接口，确认最新提交触发了Misiewicz工作流：

| GitHub run | 触发提交 | 工作流结果 | Runner | 实际执行步骤 | artifact |
|---|---|---|---|---|---|
| [40268001154](https://github.com/jackxiang0329-source/math_tran/actions/runs/40268001154) | ad2946d16f2187cb0dd0f732926556e984dd5e3e | failure | 未分配/未确认 | 0 | 0 |
| [40268166338](https://github.com/jackxiang0329-source/math_tran/actions/runs/40268166338) | 8db9f0798d7f4a994d22831f3c5819a43fda193f | failure | 未分配/未确认 | 0 | 0 |

当前作业由GitHub返回steps为空且runner_id为null，未见任何真实checkout、Python静态检查或XeLaTeX执行步骤。没有可下载的PDF artifact。
其他书籍与目录检查也曾出现同一“未执行步骤却立即failure”的症状，不能将故障唯一归咎于本书TeX。

仓库/账户层面的失败原因**仍未取得系统横幅或错误消息文本**。需要所有者在GitHub Actions运行详情、仓库Settings → Actions与个人/组织Usage/Billing页检查，并依qa/github-actions-build-runbook.md记录信息。
不能猜定是收费限制、策略或运行器故障；也不通过私自更改账户设置或仓库可见性绕过。

## 六、真实验收门槛及剩余事项

- **P0**：取得运行器和真实成功XeLaTeX日志、PDF artifact，逐页检查公式字体/排版/目录/书签/图表/索引；目前编译与视觉验收均未通过。
- **P0**：公开翻译出版与传播授权未确认，当前仅用于私人研读。
- **P1**：数学专项仍有例7.4特别的无理旋转收缩窗口论断待独立数论证明；全书375题尚未全部独立求解。
- **P2**：中文动态页码索引、原图3.3—3.7等未复绘素材、复杂公式断行需PDF之后验收。
- **源代码检查的边界**：86份TeX词法配对通过不代表源文件的实际编译、语义正确，更不代表PDF出版终验。

**本轮结论：** 完成86份TeX基本源级扫描和82条main直接input存在性核验，修复class的导言区宏包加载问题、增强静态预检脚本；真实GitHub Runner仍未执行工作流步骤。所有修订均直接推送main，本轮没有在本地生成交付物。
