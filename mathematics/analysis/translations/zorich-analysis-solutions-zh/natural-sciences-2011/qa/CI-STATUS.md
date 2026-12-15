# GitHub Actions 质检故障记录（2026-11-21）

## 已经核实的事实

- 新附册工作流：Zorich Natural Sciences companion QA
  - 运行 https://github.com/jackxiang0329-source/ruoshui-math-analysis/actions/runs/44859660001
  - 结果：completed / failure
  - 对应工作岗位名称：qa
  - 通过 GitHub 连接查询的作业 steps：0 条
- 旧两卷工作流：Zorich exercise registry QA (structure only)
  - 运行 https://github.com/jackxiang0329-source/ruoshui-math-analysis/actions/runs/44859660035
  - 结果：completed / failure
  - 对应工作岗位名称：Verify 759 exercise headings and audit ledger
  - GitHub 连接查询的 steps：0 条
- 尝试调用 GitHub 作业日志接口，返回 BlobNotFound／404；未拿到可诊断的 Python traceback 或编译错误。

两个互相独立的工作流在近似时间失败、且没有返回作业步骤记录，这并不能证明是新附册的 Python 测试代码出错，也不能据此断言一定是账户配额或平台故障。**根因尚未查明。**

## 已执行的独立结构核查

从 GitHub 主分支直接重新读取原书题解、A–I 共 9 组原创题解、main.tex、README 和源台账，检查到：

- 原书题号 1–10 连续，源台账共 13 个题/分问位置；
- A=12、B=14、C=16、D=20、E=18、F=18、G=20、H=20、I=20；
- 九组原创 158 道均有解答段；
- 主 TeX 恰引入原题解及九组原创题解；
- 基础花括号、行内及展示公式定界均无已发现的不平衡。

这属于**直接结构核查**，与 GitHub Actions 是否实际运行及通过不同。不能将这份核查称为完整 TeX 编译或数学终验。

## 可复现的检查方法

在 GitHub 仓库根目录执行：

    python3 translations/zorich-analysis-solutions-zh/natural-sciences-2011/qa/check_companion.py

在附册目录执行：

    make qa

需要生成 PDF 时再调用 make pdf（依赖 XeLaTeX、CTeX、latexmk 和共享 ElegantBook 模板）；目前没有一次成功的最新编译证据。

## 待核实问题

在 GitHub 网页的失败运行中查看工作流顶部提示、Runner 分配／账户 Actions 配额与账单、仓库 Actions 权限或平台状态，获取原始错误后再精确修复。不要以猜测方式修改已有两卷的 759 道台账或绕过质量门禁。

本文件记录的状态只针对所列运行，后续成功的运行应另行补充对应的 GitHub URL、提交 SHA 和实际作业结论。
