# 巴黎高师数学讲义精编

本项目为独立中文导读及获授权讲义译读系列，非 ENS 官方出版物。原始课程索引：https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/ 。具体原稿、作者、版本和许可须逐卷核实；未确认授权前不公开全文译稿。

首卷：抽象代数：基础与进阶。采用仓库共享 ElegantBook 4.7，XeLaTeX 编译。正文先建设原创前置知识，明确区分原创与译文。

计划：集合与映射、群、商群、群作用、Sylow 定理、环与理想、模、域扩张、伽罗瓦理论、表示论。后续扩展至分析、几何、数论、概率等方向。

验收状态（2026-12-19）：上一版双卷已实编发布，本次扩充源码提交后由 GitHub Actions 重新编译。构建通过不等于原稿全译或数学终审。

## 当前进度

抽象代数主稿含18章原创导读，非巴黎高师原稿译文。已写入 Smith 标准形、不变因子唯一性、Artin 固定域定理、有限伽罗瓦对应；本轮补充 PID 唯一分解、中国剩余定理、Eisenstein 判别法、模局部化、正规扩张及嵌入延拓，并新增有限域与 Frobenius 自同构专章。数理逻辑卷在原有部分译编和原创扩充基础上，核对原文第 13—19 页（印刷页码），新增备注2.12、定义及命题3.1—3.15、定理3.17的译编或证明扩充；3.16 的基数算术作为前置定理引用，并非独立证明。新增非标准自然数及有限结构初等等价习题。仍需逐节对照原稿，尚非连续全文译本；两卷均未经独立数学终审。

## 已核实开放许可的原稿

- Silvain Rideau-Kikuchi, *Logique*, 2024-12-11，https://www.math.ens.psl.eu/~rideau/teaching/logic/logique.pdf 。首页明确标注 CC BY-SA 4.0（https://creativecommons.org/licenses/by-sa/4.0/）。译文须保留作者署名、来源、许可链接、修改说明，并采用相同许可。已提交第一、二章部分译编片段，并推进第三章第3.1节（3.1--3.17，部分条目为扩充或概述），另有原创补充；尚非连续全文译本。
- 代数课程参考：https://www.math.ens.psl.eu/formations/algebre-1/ 。课程公开不等于讲义允许翻译再发布。

## 构建与译编验收

双卷 XeLaTeX 工作流位于 `.github/workflows/ens-mathematics.yml`。最近已核验的上一版构建 [50491359582](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50491359582) 成功，`pdfinfo` 确认抽象代数卷23页、数理逻辑卷16页，发布提交 `c025955`。本轮 PDF 以新构建结果为准。PDF：[抽象代数卷](main.pdf)、[数理逻辑卷](logic.pdf)。工作流会拒绝过期源码构建，并在并发推送时重试发布。原创补充不计作原稿译文；公式及证明仍需逐章独立复核。
