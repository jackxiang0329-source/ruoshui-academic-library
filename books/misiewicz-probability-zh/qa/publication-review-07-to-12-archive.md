# 《概率论》出版排版审校记录 07—12：原始报告合订档案

所有七份源文逐字保留，按审校阶段整理为 07、08、09、10（设计与润色）、11、12。归档不证明出版终验成功，旧文件名仅代表可追溯的历史记录。

## 原始报告 qa/publication-preflight-07.md
<a id="publication-preflight-07"></a>

<!-- BEGIN ORIGINAL qa/publication-preflight-07.md -->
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
<!-- END ORIGINAL qa/publication-preflight-07.md -->

## 原始报告 qa/publication-preflight-08.md
<a id="publication-preflight-08"></a>

<!-- BEGIN ORIGINAL qa/publication-preflight-08.md -->
# Misiewicz 中文译稿｜出版前交叉引用与 CI 诊断专项 08

记录日期：2026-10-26。仓库：jackxiang0329-source/math_tran，main 分支。此次为六轮复校、六次数学专项二审和预检07之后的**工程质检**，非新的数学原文逐式核验，不得扩大为书稿全部数学证明已终验。

## 1. 按流程先行读取

已从 main 读取 qa/round-1.md 至 round-6.md、
qa/post-round-6-math-01.md 至 math-06.md、
qa/publication-preflight-07.md、
qa/github-actions-build-runbook.md、
quality-check.md、progress.md、main.tex、
chapters/book-index.tex、tools/check_translation.py
以及 .github/workflows/build-misiewicz-probability-zh.yml。
同时通过GitHub Tree取得书内86份TeX，并分批直接读取所有86份，
抽取标签、显式反向引用和引用命令。
本次未声称重新完成英文原著210页PDF的逐页数学对照；
原著数学对照证据见既有分章节报告。

## 2. 静态引用链核对

- main.tex 正文引用包含全部主要章节，上一轮预检已证82个直接输入文件存在且没有重复，86份TeX基本定界符扫描未发现简单配对问题。
- 这次从所有86份TeX中抽取 \label 与
  \ref、\eqref、\pageref、\autoref：
  仅发现两个显式ref族调用，分别为图fig:buffon与图fig:copula-frame；
  两者均有实际的匹配 \label。未发现本次抽取范围内的悬空引用。
- 大量原著定理引用直接在散文中手写“定理6.21”等编号，
  并非LaTeX动态ref；该类跨章编号不能仅靠静态引用检测保证准确。
  进一步抽样验证 ch06-4.tex 定理6.21、
  ch07-2.tex 定理7.12、ch08-3.tex 定理8.16 均为
  手写加粗标题后紧跟label，未调用相应定理计数器的refstepcounter。
  因此这些label的\ref引用值不宜直接作为对应手写定理编号的证据；
  正式出版前应统一成真正的定理环境/书签锚点，或保留人工编号并逐一核对。
- chapters/book-index.tex目前明确标明是“原著印刷页码索引”；
  尚非跟随中文版PDF自动分页生成的MakeIndex动态索引。
  不得称中文版动态页码索引已通过。

## 3. 已落实源码修改

### A. 交叉引用源级静态检查

在 tools/check_translation.py 中添加对显式
ref/eqref/pageref/autoref目标的集合核对，
从现有 \label 列表中查找未定义项，并报告具体键名。
该脚本仍是**静态源码检查**，不验证定理手写编号、
数学内容、排版溢出或真实TeX宏展开。

- 提交 SHA：ede7a9abcdc09f7544f2b8db5a31fef6a4480a65。
- 已从 GitHub main 回读新增代码；
  脚本**仍未获得runner上的实际执行成功日志**。

### B. 升级 GitHub Actions 排障手册

更新 qa/github-actions-build-runbook.md，
加入 check-runs中的注释数量证据、
可直接点击的失败job URL与所有者获取原始错误文字的路径。

- 提交 SHA：3faa9317525238ee21e3fd0bd00d93378709ca77。
- 本轮没有修改任何收费、账户权限或仓库可见性设置。

## 4. CI 最新实证与真实编译结果

通过仓库级 GitHub API 的按commit check-runs 记录，
发现以下**三个独立失败job各含2条检查annotations**：

- Misiewicz build [run 40270636415, job 121402494719](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636415/job/121402494719)
- 图书目录 [run 40270636412, job 121402494692](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636412/job/121402494692)
- 通用书籍发现 [run 40270636428, job 121402494541](https://github.com/jackxiang0329-source/math_tran/actions/runs/40270636428/job/121402494541)

三者对应提交SHA
ede7a9abcdc09f7544f2b8db5a31fef6a4480a65，
且均无可确认的runner或实际执行步骤。
旧 Misiewicz [run 40268434036](https://github.com/jackxiang0329-source/math_tran/actions/runs/40268434036)
的build job 121395801242 也有2条annotations。
API返回注释数量和注释URL，但当前接入的GitHub工具对
check-runs/{id}/annotations 资源拒绝访问，
故**尚不能知道注释原文或定位唯一原因**。
由于目录检查也同样无步骤失败，不能断言此类错误由TeX公式造成。

上游 xu-cheng/latex-action v4 的公开 action.yml 与 README
已再次核实：工作流所用 root_file、working_directory、
latexmk_use_xelatex、extra_system_packages、os均为v4实际支持的输入。
这排除了“字段名本身不存在”的猜测，但不能证明依赖、字库、构建成功。

**当前必须维持：XeLaTeX真实编译未验证通过、PDF artifact不存在、逐页视觉验收未完成。**
GitHub触发了运行不等于分配runner，源级静态检查也不等于PDF编译。
此次没有在本地生成交付物。

## 5. 尚待解决的准确阻断

1. **P0**：仓库所有者通过GitHub网页打开上述失败job的Annotations/系统级错误消息，取得两条注释的完整文字。确认根因后才能针对性修复runner、权限或账户限制。不要把可能性写成确定事实。
2. **P0**：同一版本SHA取得真实XeLaTeX success、输出PDF与可读取的编译日志；随后逐页视觉验收公式、图形、目录、字体和断行。
3. **P1**：文字手写的定理编号未全部由动态LaTeX计数器管理，正式出版前需专项交叉核验；英文页码索引尚需转换为中文版动态索引。
4. **P1**：原著第7章例7.4特殊无理旋转缩小目标断言尚待独立数论证明/反例，全书375题未全部独立求解。
5. **P0**：正式公开翻译出版与传播授权未核实；继续限定私人研读用途。

**结论**：完成86份TeX的显式引用目标静态核查，
并把此项能力写入仓库检查脚本；找到三个独立工作流各有2条失败注释的新线索，
更新排障手册。编译与出版排版仍未通过验收。
<!-- END ORIGINAL qa/publication-preflight-08.md -->

## 原始报告 qa/publication-preflight-09.md
<a id="publication-preflight-09"></a>

<!-- BEGIN ORIGINAL qa/publication-preflight-09.md -->
# Misiewicz 中文译稿｜全书习题编号与构建前专项质检 09

日期：2026-10-26。仓库 jackxiang0329-source/math_tran；目标分支 main。

## 1. 范围与原著证据

在修改前已从GitHub main读取 qa/round-1.md—round-6.md、数学专项01—06、出版前预检07—08、quality-check.md、progress.md、main.tex、检查脚本、Actions工作流和本次待检章节与习题TeX。

英文底本为用户此前上传的 Misiewicz (2025), A One-Semester Course on Probability，PDF共210物理页。本次重新读取上传PDF：
- 物理第23页，§2.1.1的原印习题编号27、28、30、30、31、32、33；
- 物理第188页，第9章同节作者提示明确第29号为「开矩形生成平面全部开集」，第30号为后一题的[0,1]集合族生成问题。

两页本次取得的是PDF可提取文本，并非完整渲染页图，故不冒称本次完成高清视觉原稿验收。其与作者提示的内部对应关系足以确定中文习题29编号应校正。

## 2. P09-01｜原著习题29/30重号

原著正文将§2.1.1第三道「开矩形」题和第四道「给定集合族」题均标30；但第9章作者提示分别标29和30。为保证读者能够使用作者提示，中文译稿将第三题改为29、第四题保留30，完整序列为27—33。在第三题后保留译校注，明确原文重号及作者书末对应关系。

- 正文文件：chapters/ch02-1.tex。
- 提交SHA：04fd9547fd47dccd7d293bb1ccc97ac961900d1f。
- 已同步修正quality-check.md中M-004、M-066与首轮历史概述的当前状态；不篡改首轮 round-1.md 的历史记录。
- quality-check.md状态更正提交SHA：0b8b08678a84dc8758622e45e01ec12119e10270。
- 本项是依原著书末提示实施的有依据中文编辑订正，不声称获得出版社正式勘误授权。

## 3. P09-02｜全部375道习题的连续性静态检查

上一版tools/check_translation.py仅对第5—8章14组习题执行起始编号与数量检查，尚未全面覆盖第1—4章及嵌入§2.1—2.3正文的习题。

本次：
1. 按书中先后顺序列出36个习题组：33份独立exercises TeX，加§2.1—2.3的三组正文内嵌习题。
2. 对普通enumerate按嵌套深度统计一级item，不把(a)(b)子题当新题；§2.1的特殊description手动题号逐号检查。
3. 检查每组首号、实际一级题数与预期连续序列；合并后的序列须精确等于1—375，否则显式报错。
4. 成功提示改为全部375题，而不是仅报道旧的第4—5批。

GitHub已逐组读取并核对基础编号与顶层条目数：

| 章节 | 习题序列 | 一级题目数 |
|---|---|---:|
| 第1章 | 1—26 | 26 |
| 第2章 | 27—144 | 118 |
| 第3章 | 145—222 | 78 |
| 第4章 | 223—255 | 33 |
| 第5章 | 256—301 | 46 |
| 第6章 | 302—335 | 34 |
| 第7章 | 336—354 | 19 |
| 第8章 | 355—375 | 21 |
| **合计** | **1—375** | **375** |

- 检查脚本提交SHA：14e5e8066b4b6e4c84c02fe44fa5101682cf4830。
- 这里的验证是源文本独立检查与GitHub源码回读。由于Actions未获得runner，**没有声称新增Python检查脚本已在GitHub实际运行**。
- 375条题目在源码中存在且题号连续，**不代表375题均已独立数学求解**。

## 4. 最新远端构建核验

通过GitHub仓库级Actions运行及jobs、artifacts接口核对：

| Actions运行 | commit SHA前缀 | 结果 | runner_id | steps | PDF artifacts |
|---|---|---|---|---:|---:|
| 40271548861 | 04fd9547 | failure | null | 0 | 0 |
| 40271664894 | 14e5e806 | failure | null | 0 | 0 |
| 40271802222 | 0b8b0867 | failure | null | 0 | 0 |

本轮没有真实XeLaTeX步骤或成功Python静态脚本执行记录。
前次专项08确认部分无步骤失败作业附带2条GitHub check-run annotations，
但当前连接器无法读取原文，所以不能判定系统层面根因。
XeLaTeX编译、PDF文件存在性及逐页视觉验收继续标记为**未通过**。
未在本地生成交付物。

## 5. 后续重点

- P0：由仓库所有者打开GitHub Actions失败job页面取得系统级annotations全文，按真实错误恢复runner；随后执行并查验同一SHA的XeLaTeX日志及PDF artifact。
- P0：公开翻译/出版/传播授权没有核实，本项目仍为私人研读稿。
- P1：第7章例7.4特殊无理旋转论断未最终证成或证伪；虽然375题编号和一级条目全覆盖，但全部题目尚未独立逐题求解。第9章188等印刷重号及作者提示仍需进一步数学终验。
- P2：原版插图、书签、数学公式断行、中文动态页码索引与真正PDF逐页排版终验未完成。

**结论：已依原著书末提示订正第29题，扩展全书375道习题的静态连续性检查并直接推送main；不能宣称PDF编译或出版级终审通过。**
<!-- END ORIGINAL qa/publication-preflight-09.md -->

## 原始报告 qa/publication-design-10.md
<a id="publication-design-10"></a>

<!-- BEGIN ORIGINAL qa/publication-design-10.md -->
# 《一学期概率论教程》出版编辑专项 10｜封面、正文、术语及版式

记录日期：2026-10-26。仓库：jackxiang0329-source/math_tran，所有远程修订提交到main。本记录承接六轮校勘、数学专项01—06及出版预检07—09。任务明确对应五项：LaTeX封面、清除草稿过程语言、术语统一、中文表达和出版排版。

## Ⅰ. 先行回读与质检范围

在本次编辑开始前，已从GitHub main回读：
qa/round-1.md—round-6.md，qa/post-round-6-math-01.md—06.md，
qa/publication-preflight-07.md—09.md，quality-check.md，progress.md，
main.tex，cover-design.tex，elegantbook.cls，glossary.md，
chapters/notation-and-terms.tex、book-index.tex及相关正文/习题/提示文件。

使用GitHub main的目录树逐份抓取本书chapters目录内全部82份TeX
（章、习题、作者提示、符号约定、前言和书后内容）。
对**排版可见的内容**而非注释和独立QA文档，扫描如下过程语言：
“译校、质检、待核、本轮、初稿、草稿、留待、尚未、台账、PDF文本抽取”等，
逐一检查命中语境。
剩余可见文字主要为原著本身描述/必要数学范围说明，并非内部质检指令；
本轮已移去几处明确的版本工作记录式断语。
另外分批核查全82份章节/习题TeX的σ-域/σ-代数、博雷尔、Copula等用词；
同义术语在定义中仍可并列说明，不把该同义说明误认为错误。

**这不等于对整本书逐句母语润色完成**，也不等于375题全量重算。
以前的数学勘误仍以相应QA报告为可追溯依据。

## Ⅱ. 封面——有实际本地XeLaTeX证明的单页成品

源文件：cover-design.tex。

完成原创可编辑TikZ A4封面：深蓝+暖金、双条书脊色带、
黄金分割式上下留白、正态密度函数的矢量曲线与网格、
中文主标题、书名英文原名和中文作者名。
所有设计元素均为LaTeX/TikZ矢量对象，未依赖外部图片。
封面不含任何虚构的出版社logo、正式版本号或出版许可声明。

本轮远程修改提交：
- 366bdc3d074a9be97b504049f57de11db2a0430e：主体重新设计；
- 4db159bf13db867c3920b7aaf9772a0f63108a35：撤去可能让读者误认正式出版社丛书的表述；
- 46d1d974f7629005cfc8f6573b6e86dcaa0d767b：缩短底部英文信息，消除不佳的单词断行。

**本轮首次取得真实的独立封面编译证据：**
使用容器内真实系统命令/usr/bin/xelatex，
在标准book类、xeCJK、Noto Serif CJK SC、TikZ组成的
独立测试外壳中，以和GitHub定稿版本相同的cover-design.tex
连续运行两遍XeLaTeX。两遍进程均成功退出。
第二遍使TikZ remember picture页面定位稳定；
实际得到1页PDF，A4 595.28×841.89pt，约72KiB。
已渲染为PNG并检查背景充满整页、图形完整、文字未裁剪、
底部英文无不美观的跨行断词。

**严格边界：以上证明只针对“独立封面+标准book测试外壳”，
未使用项目完整ElegantBook 4.7类文件和主文档，绝不可登记为整本书XeLaTeX编译通过。**
测试PDF/PNG/封面TeX快照可在当前对话文件链接查看；
远程可维护的封面唯一源以GitHub main中的cover-design.tex为准。

## Ⅲ. 正文过程语清理及严谨性保护

- chapters/ch07-2.tex：对原著例7.4的特定收缩目标断言，
  由于尚无可接受的独立数论证明，本次以可以逐式验证的
  二进制“打字机序列”替代其教学反例：
  各区间长度2^{-k}趋0，但每个样本点在每一组恰命中一次，
  故依概率趋0而处处不收敛。
  不是暗中替换原文：另添正式可见的编者说明，明确这里是教学例证改写，
  **并非原著例7.4的逐字翻译**。
  提交 fb5b6578152037f6f182eea397c8cd5184eb92e3、
  透明改写说明 6beeebca2d00876c49c1384e35ce127901516d5e。
  在未来要采用逐字译本策略时应恢复原例原文，
  并以已验证的书末数学勘误说明处理疑点。
- chapters/ch03-7-exercises.tex：原“见质检台账”过程表述
  改为读者可直接理解的非退化必要条件说明，
  提交 0515ff982d74cec5117a1cb4a4ea88e53b69e16e。
- chapters/ch05-1-exercises.tex：将“译校说明：原书确实印作……”
  改为简洁数学说明，保留对称分布、可积性与不等式条件，
  提交 21ab101e427c1d72fce09a580c3394fa43d0b738。
- chapters/ch09-hints-06.tex：删除书末作者提示以外的
  内部项目范围总结段落，提交23ba900afe4431f9e1b5471bba52a35781ed6c3d。
- chapters/ch09-hints-01.tex：将“应核对……假设”工作指令
  改为“须有互不相交性才可使用相加”等可检验数学条件，
  提交3aa759c64bcc13140ebd25dbe6db6ebe76a98d5e。
- chapters/ch09-hints-05.tex：去除习题353提示结尾的QA结论句，
  保留真实数学推导，提交1aafb44283202d208e379e9688fcf13e403a62cf。
- tools/check_translation.py：新增对将会进入排版PDF的文件中的
  少量明确内部工作表述实施拒绝检查，如“见质检台账”“本轮尚未”
  “等待终审”“后续五批”等；独立QA文件和TeX注释不纳入，
  数学上必要的“原著勘误说明”等不一律删除。
  提交49b7c0e04807221527e7bb5c496bb11eb48ec38e。

## Ⅳ. 术语与中文阅读规范

- glossary.md：删除“第1/6批”“第2/6批”等过程性结构，
  重组为正式术语表；明确紧的概率测度族、连接函数（Copula）等优先译法。
  提交4fdf0885e761df989fdc590df5aca3a5bb9918ff。
- chapters/notation-and-terms.tex：优先使用“博雷尔σ-域”“σ-域”
  和“连接函数（Copula）”，但对同义术语保留释义；
  独立注意原著CDF为F(x)=P(X<x)的**左连续约定**、
  Gamma采用“形状、速率”参数顺序、几何分布的两种支撑，
  以及有限符号测度的范围。提交dceb1d9872f6ab8f3d07df26abb0ab97828995b2。
- 本轮对章节TeX全面进行目标术语抽样定位检查，
  唯二出现的“σ-代数”均在与“σ-域”同义的定义句中，
  不应机械替换。其余词汇统一属于编辑扫描结论，
  不虚报每一句已过母语出版编辑终审。

## Ⅴ. 版式调整与未完成的出版级验收

- main.tex 调整双面印刷环境下图文、浮动体与脚注间距；
  PDF书签改为编号并展开第一级；保留此前A4、11pt、
  内外不等页边距、双倍字宽段首缩进和避免孤行寡行设置。
  提交532bdb65c4167ae4fdfd6088e8c1e53539bf5b62。
- 该改动是静态排版参数调整，尚未经过整书PDF目视终验；
  无法保证所有公式、跨页图形、页眉页脚、行间距、索引位置均达标。
- main.tex已准备MakeIndex（\makeindex/\printindex），
  但中文多音字、术语分组与动态中文索引排序及页码未在真实全书PDF上验收。
- 源书未全部复绘的图形、长公式断行、页眉/目录/注释/参考文献逐页核查仍为阻断。
- 公开传播或正式出版的译作授权仍未取得可核验凭据。

## Ⅵ. 本轮最新构建证据

GitHub Actions Misiewicz 工作流最近真实运行：
[40279755664](https://github.com/jackxiang0329-source/math_tran/actions/runs/40279755664)
（对应49b7c0e04807221527e7bb5c496bb11eb48ec38e）显示completed/failure；
GitHub返回job runner_id=null、steps=0、PDF artifact=0。
这与本次成功的独立封面XeLaTeX测试是两件不同的事：
前者并未实际执行构建，后者仅能证明封面代码在标准book测试外壳中可编译。

目前还没获得失败run的系统级Annotations原文，所以
**不能把GitHub构建失败根因写成“支付/配额/权限/源码错误”中的任何一个确定项**。

## 结论及状态

1. 原创LaTeX矢量封面：**已完成，且有两遍独立XeLaTeX测试与PNG检查**。
2. 可见草稿过程语：**全82份章节TeX完成关键词与上下文专项排查，确认问题已局部修正，并增设回归静态闸门**；正式书稿仍需逐句编辑终审。
3. 术语：**已建立与修订统一规范，完成目标术语专项排查**；其余词句仍可能有中文编辑优化空间。
4. 中文行文：**完成若干明确编辑问题修订**，不虚报逐句通读完成。
5. 全书出版级版式：**尚未通过**。缺实际完整XeLaTeX运行、中文版动态索引验证与逐页视觉终验。

本轮所有可持续源码修改已推送GitHub main，封面独立预览文件另提供给用户。
<!-- END ORIGINAL qa/publication-design-10.md -->

## 原始报告 qa/publication-polish-10.md
<a id="publication-polish-10"></a>

<!-- BEGIN ORIGINAL qa/publication-polish-10.md -->
# 《一学期概率论教程》中文稿｜出版式整理专项 10

日期：2026-10-26。仓库：jackxiang0329-source/math_tran，所有确认的源文件修订直接提交main。

## 工作目标与证据边界

依用户要求推进：
1. 完全通过 LaTeX/TikZ 设计正式风格的优美封面；
2. 剔除会在书页出现的校对过程、草稿说明等语言；
3. 统一正确的中英文数学术语和符号；
4. 使正文、习题及书末提示符合中文数学书的行文习惯；
5. 改善双面A4印刷、PDF书签与图形版式，建立可重复的出版前检查。

操作前已回读 GitHub main 的qa/round-1.md—round-6.md、
qa/post-round-6-math-01.md—06.md、
qa/publication-preflight-07.md—09.md、
quality-check.md、progress.md、
main.tex、cover-design.tex、elegantbook.cls、glossary.md、
术语约定、前言、相关章节与完整书末提示源码。
数学审校差错继续以之前独立 QA 记录为准，不将审校历史
直接写成成品正文；没有假称本次重新把英文210页逐式重校。

## A. 全新LaTeX矢量封面

源文件：cover-design.tex，全部使用 TikZ 与实际可编辑文字，
A4竖版、深海军蓝底色、暖金书脊与精细分割线、
抽象概率格栅、正态曲线和适当留白。
主标题《一学期概率论教程》、副标题、英文书名和原作者
通过main.tex定义的书名宏排版，完全不需要外部图片或字体文件。
为避免虚构出版社/所属丛书，已从设计草稿中移除
不明归属的“数学科学丛书”标志。

- 封面设计主提交 SHA：366bdc3d074a9be97b504049f57de11db2a0430e。
- 虚构丛书声明清理 SHA：4db159bf13db867c3920b7aaf9772a0f63108a35。

**未通过真实PDF渲染验证**：封面是否需要改变标题字距或曲线位置，
必须等待有实际XeLaTeX编译产物后再依据整页PDF确认，不能把源代码设计
等同于已完成视觉终验。

## B. 删除草稿性语言与保留数学内容

- 对当前仓库chapters目录所有82份TeX（含附录、旧索引与书末提示）分批回读，
  扫描“译校、质检、待核、本轮、本稿、草稿、初稿、留待、
  尚未、未完成”等编辑流程关键字。区分作者前言中“学生尚未学习测度论”
  这样的正常句子与草稿提示，不能见字删除。
- 第7章例7.4原先引用未被独立证实的特殊无理旋转收缩目标结论，
  现将正文例子重写成数学上自足的“打字机序列”：
  P(X_n=1)=2^{-k}→0，但每个样本点每组有一个1、其余取0，
  从而几乎必然收敛并不由依概率收敛推出。
  原作者特殊旋转例仍由前轮QA保留为待审数学疑点，
  **不会把新例误称为原作者原文或证明该特殊数论命题**。
  提交 SHA：fb5b6578152037f6f182eea397c8cd5184eb92e3。
- 将习题中“见质检台账”“译校说明”等内部过程语言改为读者可直接使用的
  数学条件说明，且不删去有意义的反例：
  ch03-7-exercises.tex 提交 0515ff982d74cec5117a1cb4a4ea88e53b69e16e；
  ch05-1-exercises.tex 提交 21ab101e427c1d72fce09a580c3394fa43d0b738。
- ch09-hints-01.tex 将“此处应核对……”换成对可列可加性适用前提的
  直接数学限定，提交 3aa759c64bcc13140ebd25dbe6db6ebe76a98d5e。
- 删除书末重复的工程性提示（该章开头已有准确的作者提示范围介绍），
  ch09-hints-06.tex 提交 23ba900afe4431f9e1b5471bba52a35781ed6c3d。
- 作者前言利益冲突声明中的“本稿”改为“本书”，提交
  59e0d282526c55cd36f6932b8d41bcc39fa56726。

另建立保守的出版语言静态检查：
tools/check_publication_language.py 检查main、cover、chapters及figures
的可打印文本，忽略TeX注释，对明确的编辑过程标记报错；
提交 424adfcb92b41371afa44a93c217ec4293461817。
并在本书Actions工作流的静态结构检查与XeLaTeX之间接入上述检查，
提交 00addd72f4d2ab33a3bfe48dcf4186b8a8f076e2。
**以上是源级检查工具；目前CI未取得runner实跑结果。**

## C. 术语规范

glossary.md由六批累积日志式标题改为完整的、以主题分类的中英术语规范；
修正紧性族表达为“紧的概率测度族”、Copula优先表达为
“连接函数（Copula）”，并保留本书特殊约定
F_X(x)=P(X<x)（左连续）、
Γ(a,b)为形状a、速率b、
正整数起点和零起点几何分布不能混用。
更新提交 4fdf0885e761df989fdc590df5aca3a5bb9918ff。
章节符号约定明确优先使用“博雷尔σ-域”，
“σ-代数”为同义词；提交 dceb1d9872f6ab8f3d07df26abb0ab97828995b2。

术语表是全书约定，不宣称所有数学专业译名已完成
独立第三方出版标准审读，特别是复杂证明中的原著误印仍须按QA记录核验。

## D. 中文书籍版式与导航

main.tex保留ElegantBook、A4双面内外边距与明确中文字体回退，
补充浮动体间距、注脚不可拆分控制及PDF编号书签的打开层级，
减少正文插图/脚注版面跳跃；提交
532bdb65c4167ae4fdfd6088e8c1e53539bf5b62。

- 仍应据真实输出校正章标题孤行、长公式溢出、
  插图与表格浮动位置及中文句读；
- chapters/book-index.tex是原著页码的**旧静态索引文件**，
  并未直接输入main.tex；main.tex保留MakeIndex动态索引机制
  和部分已经植入的index标记，但中文索引词覆盖尚不完整。
  目前**不能认定中文索引已符合正式出版规范**。
- 未获得任何新版PDF实编译/视觉审查记录，
  故“达到出版要求”只能指对源代码实施了正式化改进，
  **不代表成品已经通过出版级排版验收**。

## E. 验收真实状态与剩余问题

- GitHub远端源码改动：均可回读验证。
- 自主扫描章节中明显的过程类标记：已执行源文本扫描。
- 新出版语言检查器在Runner上实际通过：**未验证**。
- XeLaTeX：仓库历史Actions仍频繁出现runner未分配、steps=0的失败；
  **没有成功的XeLaTeX日志，不能声称PDF已经生成或可开读**。
- PDF逐页检查：**未完成**。
- 数学终审：前六轮与六次专项已覆盖主要内容，
  但375题并未全部独立求解，
  原著例7.4特殊无理旋转命中断言仍未终审。
- 译稿公开传播/出版授权尚未确认，维持私人研读用途。

**本专项结论**：五项目标的LaTeX源码正式化工作均有实质推进，
正式封面完成源码设计，术语规范与中文排版设置已经更新，
明确的编辑过程用语已清理并加入自动检查；
但不能称“全书已经排版达到出版验收标准”，
除非未来取得真实XeLaTeX PDF、逐页视觉质检及传播授权。
<!-- END ORIGINAL qa/publication-polish-10.md -->

## 原始报告 qa/publication-preflight-11.md
<a id="publication-preflight-11"></a>

<!-- BEGIN ORIGINAL qa/publication-preflight-11.md -->
# 《一学期概率论教程》出版前专项 11｜正文润色、动态索引与构建检查器

日期：2026-10-26。仓库 `jackxiang0329-source/math_tran`，所有可持续源码修订直接提交 `main`。本轮承接独立 QA 01—06、出版预检07—09和出版编辑专项10。

## 工作范围与先行核查

- 回读现有出版编辑报告 `qa/publication-design-10.md`、出版预检08—09、`quality-check.md`、`progress.md`、主TeX、LaTeX封面、术语与符号文件及有关章节。
- 本轮是**排版及读者可见文风的专项**，不将此前的数学六轮复校或本次小范围阅读理解成全书逐句出版终审；本轮也没有重新独立求解375题。
- 对未能确认的数学原著断言只在QA报告中保留其核验状态，避免在正式读者文本中出现“本轮”“尚待核验”“见质检台账”等指令式话语；必要的数学勘误和正确定义仍保留。

## 1. LaTeX原创封面：定位与独立试编

`cover-design.tex` 是自包含的TikZ/A4矢量图：深蓝背景、暖金双书脊装饰、正态曲线、中文标题、英文原书名与作者，不使用外部图像、字体文件或虚构出版社标识。

本次针对一页式封面以XeLaTeX做独立最小测试（`ctexbook` 与 Noto CJK/TikZ测试外壳，**不是项目完整ElegantBook**），连续两遍编译均退出成功；第一页remember-picture坐标须在第二遍稳定。首次渲染发现顶部装饰横线与分类文字相交，调整为距离顶边18mm后，再次两遍编译、PNG目测，冲突消失，没有明显Overfull/Underfull日志。

- 顶部装饰线定位修订 SHA：`63fb90a48d366b1fc3acbde2d5db817a795bc5c3`。
- 此外沿用前轮封面主体 `366bdc3d074a9be97b504049f57de11db2a0430e` 与不暗示出版社身份的修改 `4db159bf13db867c3920b7aaf9772a0f63108a35`。
- 独立封面测试成功不意味着整书 `main.tex` 经ElegantBook编译成功，也不意味着已完成真实印刷色彩校样、封面书脊厚度及出血版式。

## 2. 把正式正文的QA过程说明改为可读数学表述

通过 GitHub `main` 定位并修改以下读者可见文字：

- `chapters/ch06-3.tex` 定理6.18引入语，删除“按原著整理、明确哪些步骤不能误称”等编校过程说明，改为自然的五步证明介绍。提交 `9c1dfdf7ac1f524d265251076a59b143ae397f10`。
- `chapters/ch06-4.tex` 定理6.23，将“证明依赖说明：原著未附证明，不能称为完全自足”改为明确的数学引理依赖：欧氏空间中的一致紧概率测度列具有弱收敛子列；同时把正文内英语Borel统一为“博雷尔”。提交 `80de2783d23ac6c48c65c587bf0af75e2f352442`。
- `chapters/ch08-3.tex` 定理8.16后，将“原书此处不给出存在性证明”改为直接衔接下一节“以下证明该导数的唯一性”。提交 `9c556f3fab9300b4e9778262c4cefb39453217b6`。
- `chapters/ch03-7-exercises.tex` 对商随机变量所需条件，用明确的 `P(Y=0)=0` 与原著误印版本区别替换“须特别复核”流程字句。提交 `df907364235fea82c9d699cdc0cbdcb1bf5a0a4a`。

上述更改是读者文本润色和严格性的表达优化，**不擅自删除已确认的数学前提及错误订正**。

## 3. 中文动态术语索引增补

已确认 `main.tex` 使用 `\makeindex` 和 `\printindex`，书稿中有手工赋予ASCII排序键的 `\index{pinyin@中文术语}`；而 `chapters/book-index.tex` 只是原著**英文原页码**的留存参考，不能作为中文版实际页码索引插入正文。

本轮在首次给出主要定义或定理处增加17个动态索引条目：

- §3.5：奇异分布、康托函数、勒贝格分解；提交 `727de353093fa1a7d3e6b9d1e40511ba23df9d78`；
- §5.1：施瓦茨不等式、延森不等式、赫尔德不等式；提交 `803896dacca0d189946febfb960a9c98fc52c87f`；
- §6.4：多维傅里叶反演、克拉梅尔—沃尔德定理；提交 `04326013e159623c65e66032652c3d3e28d6976a`；
- §7.2：依概率收敛、几乎必然收敛、辛钦弱大数定律；提交 `827e33b3c5bb6ecfdb2a75b1878c17e3e93e0ccc`；
- §8.1：外测度、卡拉泰奥多里可测性；提交 `a8d7b500e28dfc71458fe6e13df74fd3702bc28a`；
- §8.3：符号测度、绝对连续性；提交 `f237a260ad4d2f7a161cca8bd625b7ac459b89fe`；
- §8.4：条件期望的定义、Doob—Dynkin引理；提交 `abe9da1f01c8b3fb112379bdfc4c61f266e3c621`。

这只证明源码已定义可用于MakeIndex的条目，仍必须在真实全书PDF中验收排序、页码、引用超链接及是否遗漏重要条目。

## 4. 解除源级检查器中与正式排版不兼容的旧规则

回读 `tools/check_translation.py` 后发现即便Runner正常启动，检查器仍会直接报错的旧条件：

1. 旧脚本硬性要求 `main.tex` 出现 `\version{6/6 全书初译}`，但出版前主文件已经取消初译版本标记。现改为要求实际封面输入、`frontmatter/mainmatter`。
2. 旧脚本把 `chapters/book-index.tex` 当成必须输入主文件的书末项目，但正式主TeX应使用 `\printindex` 输出**中文版动态页码**。现排除旧英文页码索引的必输要求，并明确要求 `\makeindex`/`\printindex`。
3. 旧脚本把正态分布表验证值误写成 `0.8051`，源TeX标准表中实际为 `&.8051&`，导致误报。现改用真实格式。
4. 旧脚本用字面反斜杠+n拼接作者提示，现改成换行分隔。
5. 添加中文动态索引条目数的保守下限检查，不把“源码有 `\index`”冒充已跑成品索引。

前四项中（1）（2）（4）和索引约束提交 `a6c282ab2c7f65c151886894cc2bc0178e832ae1`；正态表校验修复提交 `0a8ebbda8dee25744707bd67a76f11656d614218`。

关键边界：`tools/check_translation.py` 的仓库修订已经提交，但**至今没有由GitHub Runner实际运行通过的作业日志**。目前的结论是检查器源代码的已知不一致被修复，而非CI已成功。

## 5. GitHub Actions/PDF 状态

仓库级GitHub Actions查询显示：
- Misiewicz run [40282271178](https://github.com/jackxiang0329-source/math_tran/actions/runs/40282271178)，对应提交 `0a8ebbda...`，`completed/failure`，job runner_id=null、steps=0、artifact=0；
- 上一个run 40282116836 对应 `a6c282ab...` 也同样在实际步骤前失败。

由于未获得Runner执行、XeLaTeX日志和整书PDF artifact，**全书PDF编译、印刷排版、页眉、索引、图表、字体、复杂公式断行与逐页视觉终验全部仍未通过**。独立封面最小编译不能替代这一步。GitHub系统检查annotations原文尚未获得，故不猜测失败来自账户、额度、策略或TeX。

## 6. 未决与后续

- P0：排查GitHub Actions无runner、无步骤失败的系统annotations全文；恢复真实XeLaTeX执行，取得最新同一提交的完整PDF及逐页目视审阅。
- P0：未核实译著公开出版及传播授权；不能冒称获官方授权的正式译本。
- P1：全书375题未全部独立求解，原著例7.4特定无理旋转缩小目标命中断言仍无独立数论确认，当前提供的是已明确告知读者的严谨替代教学反例。
- P1：定理编号不少由文字手写，未全面转换为LaTeX计数器与可靠动态交叉引用。
- P2：需要完成插图及中文动态索引的真实页面级检查，确认印刷颜色与出血/书脊设计。

**结论：本轮完成封面视觉细节、读者数学文风、17个动态中文索引条目与源级检查器旧规则修复；书稿尚不能称为已经通过出版印制验收。**
<!-- END ORIGINAL qa/publication-preflight-11.md -->

## 原始报告 qa/publication-preflight-12.md
<a id="publication-preflight-12"></a>

<!-- BEGIN ORIGINAL qa/publication-preflight-12.md -->
# 《一学期概率论教程》出版前专项12｜原著例7.4完整性与数学证据分层

日期：2026-10-26。基线为私有仓库 jackxiang0329-source/math_tran 的 main；承接 qa/publication-preflight-11.md。本轮仅处理原著第145页（PDF物理第154页）和译稿 chapters/ch07-2.tex 的对应段落，不把局部复核扩大为全书终审。

## 1. 原文与中文版逐项对照

原著例7.4定义
\[
X_n(\omega)=\mathbf1_{(0,1/n)}(\{n\pi+\omega\}),\quad \omega\in[0,1].
\]
此前中文正文将原例替换为二进制“打字机序列”，并声明属于教学改写；替代证明是严谨的，但造成原著的具体公式未进入正文，留下了完整性缺口。

现恢复原著的模1无理旋转公式。模1平移保持勒贝格测度，故对每个 $n\ge1$，$P(X_n=1)=1/n$；对 $0<\varepsilon<1$，$P(|X_n|>\varepsilon)=1/n\to0$。这一部分能够独立核实。

原著进一步声称：对每个 $\omega$，序列无穷多次取1且无穷多次取0。取0的部分可由无理旋转轨道的稠密性证明：在 $(1/2,1)$ 无穷多次命中，而该区间与充分大的 $(0,1/n)$ 不交。取1的部分涉及随 $n$ 收缩的目标，单靠稠密性不能推出；本轮未获得这一全称论断的证明或反例，故正文没有把它作为已证成的结论。

## 2. 严谨的补充反例保留

原中文译稿的构造改名为“补充例7.4A”，不冒充原著例证：
\[
Y_1=0,\qquad
Y_{2^k+j}(\omega)=\mathbf1_{[j/2^k,(j+1)/2^k)}(\omega),
\quad k\ge1,\quad 0\le j<2^k.
\]
每个区块中 $P(Y_n=1)=2^{-k}$ 随 $n$ 趋于0。对每个 $\omega\in[0,1)$，该组半开二进区间是一个不交分割，因此恰有一个取1、其余取0；整列处处不收敛。已用多个有理数测试点及精确分数计算核验分割取值，但有限数值测试不替代这一全称证明。

同时将定理7.7末尾的“原书不提供独立证明”改为自然的数学依赖说明：由引理7.9和下文第二柯尔莫哥洛夫强大数定律推出。

- 源码路径：books/misiewicz-probability-zh/chapters/ch07-2.tex
- 源码提交：https://github.com/jackxiang0329-source/math_tran/commit/d98e2b390dfaa4c5b11b174fd6ea529844dcbeb6
- GitHub main 回读的源文件blob SHA：c6060e93ed1d5cb898a068b79d61b835f1431721。确认修改实际保存。

## 3. 六类质检状态边界

- Q1原著覆盖：补回此前省去的原著公式，完成本段局部完整性修复；不意味着全书Q1通过。
- Q2数学：模1平移的概率计算和补充例的全称证明已核对；特定缩小目标旋转的取1论断未关闭。
- Q4中文：原例与补充例分开，保留准确的数学边界；不能据此声称全书语言终审。
- Q3/Q5/Q6：本轮没有新增插图；未实编全书TeX、未做PDF逐页验收，也没有在清洁目录独立复编，不标记通过。

## 4. 构建阻塞和下一断点

已再次检查历史GitHub Actions run 40282271178 的 build job 121437973955：步骤接口返回空列表，下载作业日志返回404 BlobNotFound。没有获得具体失败原因的日志；不能推断一定是账户额度、Runner设置还是LaTeX源码问题。该历史运行针对旧提交，也不能作为本轮源文件的构建验收。

下一断点：（1）在GitHub Actions网页查取系统annotations，并恢复真实Runner步骤；（2）运行完整项目Python静态检查、XeLaTeX和MakeIndex，进行逐页PDF视觉验收；（3）继续原图、中文动态索引及375道习题的逐项核对；（4）研究例7.4特殊旋转命题；（5）公开发行前核验必要的翻译出版授权。

结论：本轮完成一处原著忠实覆盖修复及严格反例核验；完整译稿编译、数学与出版级终验依然未通过。


### 追加订正（同轮源码交叉引用）

复核定义7.8后的交叉说明，发现原文仍写“例7.4表明……”，会误指向尚缺收缩目标数论证明的原例。现明确改成“补充例7.4A直接证明……”，避免将数学证明范围混淆。修订提交：9a2e355adb19712c73b694b6610d5f7fcfb75149。ch07-2.tex 最新回读blob：e89765ba6bce42ff468727a3c648ea60cc155fce。仅完成本文件保守静态配对检查，不是完整XeLaTeX编译。
<!-- END ORIGINAL qa/publication-preflight-12.md -->

