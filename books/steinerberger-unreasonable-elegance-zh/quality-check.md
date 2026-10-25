# 六维独立质检记录（首次建档）

原书：Steinerberger, *The Unreasonable Elegance of Mathematics* (Springer, 2025)；源 PDF 239 页。

| 维度 | 状态 | 证据范围 | 尚欠项目 |
|---|---|---|---|
| Q1 原著覆盖 | 进行中 | PDF 物理页 1—34 卷首及第 1—3 章中文初译，22 道练习 | 物理页 35—239、原文图像及书末材料 |
| Q2 数学正确 | 进行中 | 第 1—3 章中整数序列、阶乘、二项式系数、斯特林公式、考拉兹规则已做初步源级对照 | 独立数学逐式/图义终审 |
| Q3 图表准确 | 阻塞 | 图 1.1—1.3、2.1—2.9、3.1—3.2 及章末未编号漫画登记 | 除帕斯卡数字三角形可排印外，其余原图尚未精确移植或重绘；禁止声称图像合格 |
| Q4 中文术语 | 进行中 | 前言及第 1—3 章初步统一 | 全书跨章与引文逐句二校 |
| Q5 PDF 视觉 | 阻塞 | GitHub 预览工作流首次执行失败，作业未产生任何 steps | 尚无成功 XeLaTeX 产物、字体、溢出及逐页视觉验收 |
| Q6 回归复现 | 阻塞 | GitHub Actions run 40201771517：validate-catalog 与 partial-book-pdf 均 failure、各自 steps=[]、日志 404 BlobNotFound | 尚无实际脚本运行/完成证明，不能推断是 TeX 语法错误，也不能声称目录检验通过 |

注意：初译、目录登记、章节可编译性与出版社级全书验收不是一回事；后续每轮准确更新状态与阻塞项。

## 远端预览尝试记录

- 2026-10-25：[`Steinerberger Chinese translation preview QA` 第一次运行](https://github.com/jackxiang0329-source/math_tran/actions/runs/40201771517) 结论为 failure。
- `validate-catalog` 与 `partial-book-pdf` 两个 job 的返回状态均为 failure，但 GitHub API 返回步骤数组为空；读取日志出现 404 `BlobNotFound`，因此未取得任何有效编译或验证过程证据。
- 当前状态：**不能判断源代码是否能编译；Q5 与 Q6 保持阻塞，需在具有有效 runner/日志的环境重新运行。**
