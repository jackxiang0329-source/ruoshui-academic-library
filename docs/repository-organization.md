# 仓库目录与维护约定

| 目录 | 内容 |
| --- | --- |
| `books/` | 中文习题集与讲义 |
| `translations/` | 译著、来源、术语与质检 |
| `exams/` | 考研真题、高校试卷与课程作业 |
| `topics/` | 专题讲义、图谱、开放问题和大学生竞赛辅导 |
| `resources/` | 独立发布的 PDF 和 ZIP |
| `templates/` | 各工程使用的 LaTeX 模板 |
| `docs/` | 项目目录、续审断点、编译说明与跨项目复算报告 |
| `scripts/` | 仓库级目录生成和检查脚本 |

书目页提供 LaTeX 主稿、阅读版 PDF、进度和勘误。《题解精粹》和《典型问题与方法》的 `qa/reviews/` 存放逐批记录，`qa/evidence/` 存放题号与原页对照表及结构、构建报告。《题解精粹》的符号复算脚本及其输出在 `qa/checks/`。跨书复算报告在 [docs/qa/](qa/)。

《习题演练》各册使用 `batches/` 和 `figures/` 分置录入批次及插图。《解题指南》使用 `chapters/`、`figures/` 和 `qa/`。Aksoy 译著的历史报告、核验脚本和清单在 [qa/](../translations/aksoy-real-complex-analysis-zh/qa/)。

竞赛辅导教程在 [topics/undergraduate-contest/](../topics/undergraduate-contest/)。以前的路径见[跨仓库迁移快照](migration-2026-11-16.md)。

运行 `python3 scripts/repository_catalog.py` 更新[项目目录](CATALOG.md)，提交前使用同一命令加 `--check` 核对。目录由 Git 跟踪路径生成。译著的 `.migration-pending` 标记随各项目维护。题量、PDF 版本和复核状态以各书记录为准。
