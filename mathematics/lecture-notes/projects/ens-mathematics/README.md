# 巴黎高师数学讲义精编

本项目为独立中文导读及获授权讲义译读系列，非 ENS 官方出版物。原始课程索引：https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/ 。具体原稿、作者、版本和许可须逐卷核实；未确认授权前不公开全文译稿。

首卷：抽象代数：基础与进阶。采用仓库共享 ElegantBook 4.7，XeLaTeX 编译。正文先建设原创前置知识，明确区分原创与译文。

计划：集合与映射、群、商群、群作用、Sylow 定理、环与理想、模、域扩张、伽罗瓦理论、表示论。后续扩展至分析、几何、数论、概率等方向。

验收状态：项目初始化；原稿授权、逐章精译、实际编译及 PDF 发布均未验收。

## 当前进度

抽象代数主稿已有16章原创导读初稿，非正式译文。Smith 标准形与模分解存在性、Artin 固定域定理已补入；分解唯一性、完整伽罗瓦对应、代数几何及习题体系仍待完善。未完成独立终审、实际编译或 PDF 发布。

## 已核实开放许可的原稿

- Silvain Rideau-Kikuchi, *Logique*, 2024-12-11，https://www.math.ens.psl.eu/~rideau/teaching/logic/logique.pdf 。首页明确标注 CC BY-SA 4.0（https://creativecommons.org/licenses/by-sa/4.0/）。译文须保留作者署名、来源、许可链接、修改说明，并采用相同许可。已提交定义1.1、1.17、定理1.22及定义1.23--1.24的部分译述，另有原创补充；尚非连续全文译本。
- 代数课程参考：https://www.math.ens.psl.eu/formations/algebre-1/ 。课程公开不等于讲义允许翻译再发布。

## 构建与译编验收

数理逻辑现有5章；原稿第7页合取与析取公式已订正。双卷 XeLaTeX 工作流位于 `.github/workflows/ens-mathematics.yml`，首次运行编号 50485700811。查询时运行中，尚无成功编译或 PDF 发布证明。原创导读不得计入正式翻译页数。
