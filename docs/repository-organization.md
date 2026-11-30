# 仓库目录与维护约定

## 2026-11-30 卓里奇自然科学附册精简

13份原题及原创专题正式TeX合入既有 solutions.tex；154,094字节原文回读13/13 SHA一致，保持10道原题与218道原创题分类，现有质检和台账改指合订正文。全库963→951（净减12，新增0）。本次未运行新版Python或XeLaTeX。

## 2026-11-30 Mooculus 正文连续合订

第6—15章10份源码合为两个正式连续正文区段，16章合为四份正式区段。16/16章原SHA逐段回读一致，原数学审校脚本改用独立临时目录恢复原章路径，活跃源码不额外归档。全库971→963，净减8。新版质检和实际XeLaTeX未运行。

## 2026-11-30 Aksoy 数学门禁及波利亚分册共享

Aksoy M01—M11共11份阶段脚本并入既有 LEGACY_QA.md，原始45,263字节逐件SHA验证通过，既有读取器提供逐项或分进程统一执行。波利亚两册删除7份与合订本SHA、尺寸完全一致的题解、索引、封面和标志副本，改为直接引用同一正式文件，保留不同版本正文与类文件。活跃文件989→971（净减18，新增0）。新入口及XeLaTeX未实际执行，保留待验状态。

## 2026-11-30 Aksoy 正文深度精简

50份附属插图、证明与习题解析文件直接内联到六个既有正文区段，新增文件0。220,055字节原模块回读重算 Git blob SHA 50/50一致；六个正文可逆还原6/6一致。原 main 入口不变，现有合订清单和历史读取器增加模块校验与单件提取，兼容历史检查；未运行实际新版数学质检或XeLaTeX。全仓库活跃文件1039→989，净减50。

## 2026-11-30 同济高数百图深度精简

100份散图源文件合订为6个知识板块，全部原图源码回读提取、按字节重算 Git blob SHA 100/100一致。保持图注、标签、100个调用顺序及原有数值检查和 PGFPlots 结构检查。两套百图合计200份原图源文件变为12份正式源码，累计净减188份。全仓库活跃跟踪文件1133→1039，本次净减94。未执行新版 Python 检查器或 XeLaTeX；此前复变图谱 Actions 显示失败，日志接口404，尚不能判定具体原因。

## 2026-11-30 复变函数百图深度精简

100份独立图形源文件无损合订为6份知识板块TeX，直接由[主稿](../topics/complex-analysis-tikz/main.tex)调用，不生成平行归档。原图名、字节数及Git blob SHA记录在合订块中；合订内容回读提取100/100一致，全部100个原调用顺序不变。逐图提取和检查入口保留，数学复算规则不删。活跃跟踪文件1227→1133，净减94。本轮尚未运行新版Python检查器或实际XeLaTeX/PDF视觉验收。

## 2026-11-30 第二批深度精简：数学复算统一

11组独立复算（8组跨书复算、3组题解精粹复算）的22份原脚本及报告合入 [统一档案](qa/MATH-REVIEW-ARCHIVE.json)；原路径、字节数和Git blob SHA均保留并逐项重算一致，原始JSON可解析。统一入口 `python3 scripts/verify_math_reviews.py --list`；`--check` 校验；`--batch 原脚本名` 或 `--all` 在临时目录执行并比对结果；`--extract 原完整路径` 恢复原件。旧历史引用以档案中原路径检索，原始提交也完整保留。本次未实际重跑全部数学复算或XeLaTeX，不作为新增质检。跟踪文件1247→1227，净减20。

## 2026-11-30 中文书稿深度精简

《数学分析精选习题全解》10份逐批复审报告（032–041）合订为[复审历史](../books/selected-exercises-solutions/qa/REVIEW-HISTORY.md)，每段保留原文件名、字节数、SHA及原文，恢复段落重算Git blob SHA核对10/10一致。修复进度文件中的原报告引用，正文16章、755条题号台账、双册编译入口和质检脚本保持原样。跟踪文件1256→1247（净减9）；本轮未新增数学复审，未运行XeLaTeX。

## 2026-11-30 分类整理

当前全树盘点为 1256 个跟踪文件、48 个独立资料工程（工程不等于书册数）。统一入口为 [分类总目录](CATALOG.md)，按中文习题、中文教材原件、真题、专题、外文译著与原件、讲义分组；同一工程仅列一次。分卷主稿、原件目录、进度、勘误、质检目录均从实际跟踪路径提取。新增工程必须补充分类后再生成目录，禁止静默漏列。

保留现有物理路径与文件内容，避免破坏 17 个工作流、LaTeX 引用和原件 SHA 清单。本轮只更新首页、分类目录、目录生成器及本维护说明；不删除任何数学资料，也不新增批次报告。现有相同 SHA 的模板、封面和章节副本仍可能是独立编译依赖，不按相同 SHA 直接删除。后续若确需迁移或合并，须先核验引用、来源台账与实际编译。

目录维护命令：`python3 scripts/repository_catalog.py`；校验：`python3 scripts/repository_catalog.py --check`。当前目录检查不代替数学复审或正式编译。

## 第二轮全仓库深度精简（2026-11-22）

这次不再删除数学来源信息，而是将大量逐批复核资料**无损合订并统一读取**：

| 区域 | 精简前活跃文件 | 精简后活跃文件 | 可追溯来源 |
|---|---:|---:|---|
| 《数学分析题解精粹》历史数学复核 `qa/reviews/` | 52 | **1** | [带原文件名/锚点的全文历史](../books/problem-solving-essence/qa/reviews/HISTORY.md) |
| 《典型问题与方法》历史数学复核 `qa/reviews/` | 61 | **1** | [带原文件名/锚点的全文历史](../books/typical-problems-methods/qa/reviews/HISTORY.md) |
| Aksoy已完成阶段独立 QA 脚本 | 24 | **1 源码档案** | [逐份源码及SHA](../translations/aksoy-real-complex-analysis-zh/qa/scripts/LEGACY_QA.md) |
| 《题解精粹》 `qa/evidence/` 来源证据 | 57 | **1 JSON** | [57条记录、原SHA与字节数](../books/problem-solving-essence/qa/EVIDENCE.json) |
| 《典型问题与方法》 `qa/evidence/` 来源证据 | 76 | **1 JSON** | [76条记录、原SHA与字节数](../books/typical-problems-methods/qa/EVIDENCE.json) |

对证据 JSON 的**133项原 Git Blob SHA-1 已独立逐条重算并全部一致**；
两书各自的 `check_source.py` / `check_structure.py` 同时改成
直接从数据合订本读取并验证 SHA，不需要恢复分散 CSV 才能运行。
旧 CSV 与单篇报告仍可通过
[第二轮精简前备份](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-deep-simplify-2026-11-22)
从 GitHub 提取。

**统计：**第一阶段结束时1,564个受跟踪文件；第二阶段减少**265个**，
现在共有**1,299个受跟踪文件**（相对最初1,595个共减少296个），
并保留**94个有实际内容的目录**。本轮没有删除任何题目或答案TeX、
数学图形、译文正文、原始资料PDF/ZIP、公开阅读PDF、当前可执行出版和
数学质检门禁。目录仍然保留，是为保持各书项目、源图与出版路径独立；
合并源文件夹只是把目录数压低，不代表正确精简。

**仓库大小说明：**本轮是减少活跃文件数量和维护成本，
不是无损压缩内容体积；为了确保可恢复，合订本仍含全部旧文字，
历史 Git 对象及备份分支仍占据仓库历史空间。后续不能在未经
LaTeX依赖/图形引用/法律来源授权核对时删除成品、模板与独有材料。

---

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

书目页提供 LaTeX 主稿、阅读版 PDF、进度和勘误。《题解精粹》和《典型问题与方法》的 `qa/reviews/` 存放逐批记录，`qa/evidence/` 存放题号与原页对照表及结构、构建报告。《题解精粹》与跨书历史符号复算已统一归入 [复算档案](qa/MATH-REVIEW-ARCHIVE.json)，保留原始路径供提取。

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

## 2026-11-22 第三阶段：博士家园精简完成

- 11份旧分批检查脚本与3份院校专用回归检查脚本，合并为 [单一运行器](../scripts/check_boshi_15pass_all.py)，共14组检查规则仍可分别执行（`--batch 01` 等）或统一执行（`--all`），并加入对应 GitHub Actions 工作流。
- PDF物理页64–938的14份审计报告，完整归入 [逐批审计合订本](BOSHI_PAGE_AUDITS.md)，使用一批一标记和独立页码断言；第01批及3003/1044累计总账仍在 [来源台账](BOSHI_15_PASS_SOURCE_LEDGER.md)。
- 本阶段由第二阶段的**1,299文件/94目录**缩至**1,273文件/94目录**，**净减少26个文件**。原校卷题目/解析TeX、938页原始PDF的来源信息、已发布PDF/ZIP和数学QA规则不因这次归并而删减。
- 目录94个主要承载独立书稿、图件、译著或出版依赖，没有确认无引用之前不强行并目录。Git历史与先前备份分支保留原路径，可逆恢复。代码提交不等于XeLaTeX构建或严谨数学证明已经验收。


## 第四阶段：3,003题原始编译源码按学科与章节重构（2026-11-22）

三种来源共有3,003个原一级题号，其中数学分析2,380题、高等代数623题。原先318份已编译源稿、2份原创补充稿和1份大连理工待核稿，已经重构为30份正式知识章节与2份独立原创章节；另有1个只保存9道未核题的pending文件。正式入口是 [analysis.tex](../exams/graduate-entrance-problems/analysis.tex) 与 [algebra.tex](../exams/graduate-entrance-problems/algebra.tex)，共享排版样式但独立编译。

完整题号与旧文件、章节关系见[3,003行来源索引](../exams/graduate-entrance-problems/source-map.tsv)。旧源稿全文和所有历史审计脚本均可通过[重构前原样备份](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-topic-3003-refactor-2026-11-22)恢复。已停止维护依赖旧源文件路径的三个历史批次脚本，正式QA由[全库结构检查](../scripts/check_graduate_entrance_project.py)与[博士家园15批审计](../scripts/check_boshi_15pass_all.py)代替。

原合卷阅读PDF作为历史归档保留在 [legacy/solutions-combined.pdf](../exams/graduate-entrance-problems/legacy/solutions-combined.pdf)，不是新学科独立编译验收成品。两份独立PDF须以真正XeLaTeX工作流成功为准。为避免误删，数学试题来源疑点和质量问题仍通过SOURCE_GAPS、ERRATA和原审计保留，章节重构不代表数学证明全部重新审核。
