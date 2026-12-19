# 巴黎高师数学讲义精编

本项目为独立中文导读及获授权讲义译读系列，非 ENS 官方出版物。原始课程索引：https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/ 。具体原稿、作者、版本和许可须逐卷核实；未确认授权前不公开全文译稿。

首卷：抽象代数：基础与进阶。采用仓库共享 ElegantBook 4.7，XeLaTeX 编译。正文先建设原创前置知识，明确区分原创与译文。

计划：集合与映射、群、商群、群作用、Sylow 定理、环与理想、模、域扩张、伽罗瓦理论、表示论。后续扩展至分析、几何、数论、概率等方向。

验收状态（2026-12-19）：两卷均已用 XeLaTeX 成功编译，PDF 已推送至 `main`。本状态仅确认构建与文件发布，不代表全书译稿或数学终审完成。

## 当前进度

抽象代数主稿含16章原创导读，非巴黎高师原稿译文；本轮补全有限生成无挠阿贝尔群自由性的清分母嵌入证明。Smith 标准形与模分解存在性、Artin 固定域定理已写入；分解唯一性、完整伽罗瓦对应及习题体系仍待完善。数理逻辑卷含经许可原稿的部分译述与较多原创扩充，并非连续全文译本；本轮新增定义2.1--2.7关于语言、结构、项、公式及赋值语义的译编，并订正了对原稿中析取、合取标签互换的说明。两卷均尚未完成独立数学终审。

## 已核实开放许可的原稿

- Silvain Rideau-Kikuchi, *Logique*, 2024-12-11，https://www.math.ens.psl.eu/~rideau/teaching/logic/logique.pdf 。首页明确标注 CC BY-SA 4.0（https://creativecommons.org/licenses/by-sa/4.0/）。译文须保留作者署名、来源、许可链接、修改说明，并采用相同许可。已提交定义1.1、1.17、定理1.22、定义1.23--1.24及定义2.1--2.7的译编片段，另有原创补充；尚非连续全文译本。
- 代数课程参考：https://www.math.ens.psl.eu/formations/algebre-1/ 。课程公开不等于讲义允许翻译再发布。

## 构建与译编验收

双卷 XeLaTeX 工作流位于 `.github/workflows/ens-mathematics.yml`。运行 [50488422466](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50488422466) 成功，`pdfinfo` 确认抽象代数卷20页、数理逻辑卷15页；发布提交为 `91f85d7`。PDF：[抽象代数卷](main.pdf)、[数理逻辑卷](logic.pdf)。工作流会拒绝过期源码构建，并在并发推送时重试发布。原创补充不计作原稿译文；公式及证明仍需逐章独立复核。
