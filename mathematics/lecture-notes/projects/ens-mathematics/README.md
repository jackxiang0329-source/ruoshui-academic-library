# 巴黎高师数学讲义精编

本项目为独立中文导读及获授权讲义译读系列，非 ENS 官方出版物。原始课程索引：https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/ 。具体原稿、作者、版本和许可须逐卷核实；未确认授权前不公开全文译稿。

首卷：抽象代数：基础与进阶。采用仓库共享 ElegantBook 4.7，XeLaTeX 编译。正文先建设原创前置知识，明确区分原创与译文。

计划：集合与映射、群、商群、群作用、Sylow 定理、环与理想、模、域扩张、伽罗瓦理论、表示论。后续扩展至分析、几何、数论、概率等方向。

验收状态（2026-12-19）：本轮两卷均通过 GitHub Actions 的 ElegantBook 4.7 / XeLaTeX 实编并发布至 main；构建通过不等于原稿全译或数学终审。

## 当前进度

抽象代数主稿含20章原创导读，非巴黎高师原稿译文；本轮新增正合序列、投射与平坦模、张量右正合、局部化正合性、局部环与 Nakayama 引理、有限生成投射模局部自由性及配套习题。数理逻辑卷增至6章，本轮核对原文印刷页码19—29，推进原稿3.18—3.47：可定义集、初等图、向上 Löwenheim–Skolem、Robinson 共同初等扩张、量词消去五项判据、向量空间、代数闭域及 Tarski 定理、Chevalley、零点定理、Lefschetz 原理、Ax 定理。3.28 的同构超幂定理仅述结论；3.34 的拓扑解释及部分备注仍待完整译编。补充类型与素理想双射的满射性、强零点定理的 Rabinowitsch 证明，以及原创习题。对原稿常元记号、量词消去判据的蕴含编号与部分证明笔误作数学订正。两卷尚未完成独立终审，逻辑卷尚非连续全文译本。

## 已核实开放许可的原稿

- Silvain Rideau-Kikuchi, *Logique*, 2024-12-11，https://www.math.ens.psl.eu/~rideau/teaching/logic/logique.pdf 。首页明确标注 CC BY-SA 4.0（https://creativecommons.org/licenses/by-sa/4.0/）。译文须保留作者署名、来源、许可链接、修改说明，并采用相同许可。已提交第一、二章部分译编片段，并推进第三章（3.1--3.47，部分为扩充或概述，个别备注未完整译编），另有原创补充；尚非连续全文译本。
- 代数课程参考：https://www.math.ens.psl.eu/formations/algebre-1/ 。课程公开不等于讲义允许翻译再发布。

- 下一卷已核实来源：Silvain Rideau-Kikuchi, *Model theory of valued fields*, 2024-09-17，61 页，https://www.math.ens.psl.eu/~rideau/teaching/val/vf.pdf 。首页明确 CC BY-SA 4.0；拟译名《赋值域的模型论》，本轮仅完成来源与许可核查，尚未启动第三卷源码或 PDF。作者网站其他讲义未核实明确许可，不列入已授权译本。

## 构建与译编验收

双卷 XeLaTeX 工作流位于 `.github/workflows/ens-mathematics.yml`。本轮构建 [50492929162](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50492929162) 成功，`pdfinfo` 确认抽象代数卷29页、数理逻辑卷26页（合计55页），源码提交 `47749bb`，PDF 发布提交 `13c9f20`。构建日志未检出 Overfull \\hbox、Missing character 或 Undefined control sequence。PDF：[抽象代数卷](main.pdf)、[数理逻辑卷](logic.pdf)。工作流拒绝过期源码构建，并在并发推送时重试发布。原创补充不计作原稿译文；公式及证明仍需逐章独立复核。
