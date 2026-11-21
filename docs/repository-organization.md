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

## 2026-11-22 精简规则（第一阶段已执行）

仓库保留 `books/`、`translations/`、`exams/`、`topics/`、`resources/`、`templates/`、`docs/`、`scripts/` 八类工作目录，不为追求浅层目录数量而合并无关书稿或删除原卷资源。一本书的一份 LaTeX 主稿、其引用的章节、图像、模板与校勘记录构成完整可编译单元。

- **活跃说明保持短小。** 顶层 `README.md` 做导航；考研 `README.md` 描述使用方法，`PROGRESS.md` 只列当前题量与待核项，`docs/CONTINUE.md` 只列现行跨项目断点。历史累积记录通过 Git 历史与独立来源审计查阅，不再在三份文档里反复堆积。
- **统一运行入口。** 考研结构质检以 `scripts/check_graduate_entrance_project.py` 为准，负责全题库引用、来源 ID、题解环境以及 15 批页码；GitHub Actions 不再每录几十题新增一个永久执行步骤。特定的数学印式或批次页码详审仍保留在 `docs/BOSHI_*` 和相关 `scripts/check_boshi_*` 中。
- **禁删资产。** 不删除章节 `.tex`、学校试题 `.tex`、参考原卷、已发布 PDF/ZIP、译著术语和质检证据。旧工作流与 32 个按日期命名的临时累计检查脚本已由统一检查取代，精简前文件完整保留在 [备份分支](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-simplify-2026-11-22)。
- **构建产物有边界。** 新生成的 `.aux`、`.log`、`.out`、`.toc`、`build/` 应受 `.gitignore` 控制；用于公开阅读的 `solutions.pdf` 仍保留。已有多个项目内同 SHA 的封面、字体/类模板在 Git 对象层去重，不在确认各项目编译路径前擅自删除。
- **第二阶段需逐项目核验。** 对 `books/`、`translations/`、`topics/` 的目录继续按主稿引用、Git SHA、发布清单和工作流做可达性检查，再处理冗余临时文件；禁止按扩展名全局批量删除。

**本次初步盘点：**精简前 1,595 个跟踪文件、96 个目录、`scripts/` 59 个脚本；先删除 32 个日期快照脚本、引入 1 个统一检查入口后，跟踪文件约 **1,564** 个、`scripts/` **28** 个，目录结构不变，题库与出版资源不变。工作流由 48 个脚本执行步骤缩为 1 个统一脚本检查。
