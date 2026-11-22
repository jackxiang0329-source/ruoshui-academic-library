# 考研数学分析与高等代数｜题目、解析与来源

本项目是 **三千弱水** 数学分析仓库的考研题库；以 LaTeX 为主版本，按原书一级题号保存题面与独立解析。不同原卷的相同考点保留各自来源，缺印题面不得由答案猜造。

## 快速入口

- [ElegantBook 主稿](main.tex)｜[阅读版 PDF](solutions.pdf)（PDF 是否与最新源码同步，以 Actions 构建结果为准）
- [当前进度与各类题源数量](PROGRESS.md)｜[勘误](ERRATA.md)｜[题源缺口](SOURCE_GAPS.md)
- [博士家园 938 页、15 批页码与去重总账](../../docs/BOSHI_15_PASS_SOURCE_LEDGER.md)｜[14份逐页审计合订本](../../docs/BOSHI_PAGE_AUDITS.md)
- [全库结构质检](../../scripts/check_graduate_entrance_project.py)｜[博士家园14项专项回归质检](../../scripts/check_boshi_15pass_all.py)｜[GitHub Actions](../../.github/workflows/graduate-entrance-problems.yml)

## 来源一级题号（截至 2026-11-22）

| 题源 | 数量 |
|---|---:|
| 《考点解析》 | 1,417 |
| 博士家园·中科院专卷 | 149 |
| 博士家园·其他院校 | 895 |
| 刘博雷、伊平·数学分析 | 246 |
| 刘博雷、伊平·高等代数 | 296 |
| **合计** | **3,003** |

另有 **24 道原创拓展题**，独立标注为拓展训练，不冒充原书题目。上述数字为来源编号统计，**不代表每一道证明已经通过独立数学同行审校，也不等于 3,003 道不同数学题型**。

## 目录使用

`main.tex` 只负责排版结构与分卷引用；同目录的 `fecit-*`、`forum-*`、`liu-yi-*`、`original-supplement-*` TeX 文件分别保存题面与解析。题干、年份、页码和校勘必须留在所属分卷，不为了减少文件数而拼接成难以追溯的巨大 TeX 文件。

从仓库根目录运行 `make graduate-entrance-problems`，预期输出 `build/graduate-entrance-problems/main.pdf`。提交源码会触发统一结构检查及 XeLaTeX 构建；最终 PDF 是否构建成功以工作流结果为准。

## 来源与质量边界

博士家园原始合订 PDF 共 938 页，已完成 15 批来源页码巡查。部分页面是重复参考解、个人整理稿或匿名数学专题，不得当成大学官方考研原卷。浙江 2007 数分 8 个新题号来自个人图像整理稿；浙江 2008 高代缺完整原题；中科大 2015 回忆卷有遗忘的矩阵；武汉 2015 数分存在原印错误；部分扫描页损坏。详细证据按 [来源台账](../../docs/BOSHI_15_PASS_SOURCE_LEDGER.md) 与 [缺口](SOURCE_GAPS.md) 核对。

## 精简与历史恢复

为避免 README 长期叠加旧批次，本页只展示**现行状态**。历史逐批详情仍有 Git 提交记录及博士家园各批审计；精简前原样仓库保留在 [备份分支](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-simplify-2026-11-22)。
