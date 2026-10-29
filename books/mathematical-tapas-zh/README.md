# 《数学小品》中文合订本 / Mathematical Tapas

原著：Jean-Baptiste Hiriart-Urruty，*Mathematical Tapas*, Volume 1（Springer, 2016）与 Volume 2（Springer, 2017）。本仓库为私人研读、翻译及校勘工程；原著受版权保护，**未取得公开出版或商业传播授权**。

## 主分支最新合订状态（2026-10-28）

第一卷卷首四份历史源码已经通过 [PR #69](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/69) 以 squash 方式正式合入 `main`，从4份归并为 `chapters/volume1-original-frontmatter.tex` 一份；原文件名、四个原Git Blob SHA和精确原文段仍可由源码标记恢复，`qa/verify_volume1_frontmatter.py` 的原有 27 类题号索引核验继续有效。因此本书在 `main` 的 TeX **100→40份（累计净减60份）**，与此前PR #52累计完成的100→43形成衔接。原书语义、数学、XeLaTeX/PDF完整验收仍未取得通过证据，不能把源码无损整理等同出版级通过。下文包含较早整理分支的历史进度记载，以本节和 `main` 实际树为准。

## 当前工程

- **唯一主编译入口**：`main.tex`；两卷合订，ElegantBook 4.7 风格，A4、XeLaTeX；`cover-design.tex` 为 TikZ 原创封面。
- **题号覆盖**：第一卷 333 道，第二卷 230 道（含 8 道原著开放问题），合计 563 个编号题目。编号齐全不等于每道题已完成数学、原著或出版级审校。
- **提示／答案**：已录入原著所提供的独立提示、答案与评注，并将译者补证与原作者原文区分。已校的疑点与已撤销的误判见勘误台账。
- **成书状态**：历史记录包括 2026-10-25 的整书本地 XeLaTeX 编译及局部页面目检；这不是对**当前提交**的重新编译证明。最新完整 GitHub Actions、逐页插图审查、全部数学证明及出版授权仍须独立核实，不能直接宣称最终出版验收通过。

## 编译与检查

在书籍目录中执行：

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

构建前的源码卫生、题号结构与数学回归由仓库 [`build-pdf.yml`](../../.github/workflows/build-pdf.yml) 指定的 Python QA 脚本执行。可先运行：

```bash
python3 qa/verify_publication_hygiene.py
```

编译产生的辅助文件及完整 PDF 不提交到 Git 树；正式 PDF 由授权的 Actions Artifact 或 Release 提供。工作流失败或没有真实 runner 执行步骤时，不可视为已经编译成功。

## 阅读与维护索引

| 文件 | 作用 |
|---|---|
| [`main.tex`](main.tex)、[`chapters/`](chapters/) | 现行可编辑 LaTeX 源码（正文、提示与答案） |
| [`progress.md`](progress.md) | 续译位置、提交基线、审校进度 |
| [`quality-check.md`](quality-check.md) | 数学、文字、排印检查及未完成项 |
| [`errata.md`](errata.md) | 原著印错、译稿误录、历史误判和补证的分类追踪 |
| [`qa/coverage-audits.md`](qa/coverage-audits.md) | 原著覆盖及补译台账（两份历史报告完整合订） |
| [`qa/round-audits.md`](qa/round-audits.md) | 六轮逐页审校、收尾质检、原书答案三组历史报告合订 |
| [`qa/runner-audits.md`](qa/runner-audits.md) | GitHub Actions 故障排查记录合订 |
| [`qa-six-dimensions.md`](qa-six-dimensions.md)、[`terminology.md`](terminology.md) | 六类质量要求及统一数学术语 |
| [`qa/`](qa/) | 可重复运行的专项数学、章节与出版前置检查 |

此前 README 按日期累积的几十轮修订、试编和题号详述已归并为上述入口说明。历史原文仍可在 Git 历史中追溯；**权威状态以最新源码、进度／质检台账及真实 CI/PDF 证据为准**，不能以旧试编、旧页数覆盖新版本。

### 2026-10-28：第二卷按题无损内嵌（PR #52）

- 在既有的两卷合订成果上，将第192—198题的**7份译者补证**及第210、219—222题的**5份原书答案**嵌入对应题目章节，12份独立TeX文件从工作树移除，书中正文和题解的先后顺序不变。
- 每份独立旧源码的Git Blob SHA、原文件名及 `BEGIN/END EMBEDDED SOURCE` 标记全部保留；已从原整理基线逐字符回比 **12/12** 完全一致。旧版本可从Git历史提取；`qa/verify_publication_hygiene.py` 新增回归校验哈希、顺序和旧输入路径。
- 第202、205、207题的3份独立补证暂予保留，因它们仍由独立排版烟雾测试直接输入；第二卷插图及原书开放问题文件保持独立。
- 本书全部TeX从主分支**100→46份**（累计净减**54份**）；相较此次操作前Draft分支的58份再净减12份。无需减少图档/测试稿数量来凑数字。
- 当前静态完成原源回比和标记检查，**并非完整Python数学回归、XeLaTeX整书编译或PDF逐页视觉验收成功**；整理PR仍是Draft，主分支未动。

### 2026-10-28 补充：第二卷卷首四节无损合订（100→43份TeX）

- 把第二卷原书扉页/出版信息、作者前言、符号约定、难度与主题分类四份 TeX **按原 `main.tex` 输入顺序合为** `chapters/volume2-original-frontmatter.tex`；保留各节 `\\chapter*` 与目录条目、原文件名、Git Blob SHA及原文段边界，旧四段逐字符回比 **4/4 一致**。
- `main.tex` 四处卷首输入改为一处；整书原先100份TeX，整理分支此前58→46份，本次进一步**46→43份**，累计净减少 **57份（57%）**。目前主入口直接引用 **28处均存在且无重复**。
- `qa/verify_publication_hygiene.py` 在既有12段补证/答案 SHA 检查基础上新增卷首4段的源SHA、顺序、旧散文件缺失验证（共16个历史逻辑源段受审计）；该Python脚本已在 `.github/workflows/build-pdf.yml` 所列检查流程之中。
- 第202、205、207题独立补证、相关烟测、作者开放题和插图仍保留；本批按源文件回比与Git目录静态核验完成，但**未通过新分支整书Python数学QA、XeLaTeX、PDF逐页视觉核验**。最新catalog运行 **#40634885214** 为 completed/failure、job **steps=0**，是步骤执行前失败；PR仍保持Draft，不合并main。

### 2026-10-29：第二卷13份 Python 数学专项回归无损合并

原 `qa/verify_124_188_219.py` 至 `qa/verify_open_problems_223_230.py` 中由构建流程依次执行的13份脚本，现完整归入 `qa/verify_volume2_batches.py`（13→1）。每份原始源码和 Git blob SHA-1、UTF-8 字节数保留，执行时在**独立 Python 子进程**中恢复历史文件名、`__file__`、导入目录和正常错误退出行为；各原脚本执行顺序保持与历史 Actions 相同。运行 `python3 qa/verify_volume2_batches.py --verify-only` 查看归档核验，`python3 qa/verify_volume2_batches.py` 执行全部13份回归；原旧文件名仍可用位置参数单独执行。未修改任何 TeX 正文、数学证明或图档；真实回归和 PDF 质量最终以独立成功日志为准。

### 2026-10-29：第一卷8份分段数学回归归档

已将第一卷第38—333题8份区间型数学检查源码无损归入 `qa/verify_volume1_batches.py`（8→1），覆盖原 `verify_volume1_038_074.py` 至 `verify_volume1_297_333.py`。各份历史源码、字节长度、Git Blob SHA-1 与原运行顺序均可自动核对，数学断言原样保留，每份测试在独立子进程中执行。使用 `python3 qa/verify_volume1_batches.py --verify-only` 核查原源码 SHA，使用 `python3 qa/verify_volume1_batches.py` 执行八份原回归；可使用历史文件名位置参数只运行一份。本项不涉及其他第一卷专用 QA、翻译正文、数学公式、源插图或 XeLaTeX 参数；不得把静态归档视为新版本完整回归与出版终验。


## 2026-10-29：第一卷四份定点数学质检无损合并

原 `qa/verify_volume1_early_14_26_31.py`、`qa/verify_volume1_060.py`、`qa/verify_volume1_317.py`、`qa/verify_volume1_318_319.py` 的四份Python源码已**4→1**原样合入 `qa/verify_volume1_special_archive.py`，净减少3个物理文件。新入口记录旧Git Blob SHA-1、UTF-8字节长度与历史原文件全文；`--verify-only` 校验完整性；传递旧文件名可单独运行，`--math-only`、`--root` 等参数保持传给原程序。主构建仍在原先的四个测试位置分别执行，且先做SHA/AST完整性预检；已经归并的八个区间QA、跨章节质量审查和卷首检查保持独立。没有修改数学证明正文、TeX和原图，不能将源码一致性测试称为全书数学/PDF验收。


### 2026-10-29 第一卷卷首与跨章QA也并入既有专项归档

为进一步减少零散小脚本而不减数学检查，将原 `qa/verify_volume1_frontmatter.py` 与 `qa/verify_volume1_crosschapter.py` 的全文、Git Blob SHA、字节数，加入已有的 `qa/verify_volume1_special_archive.py`。当前该归档由四份扩至六份历史源码，仍为**一个物理Python文件（本轮再净减2份）**，保留独立执行及 `--math-only`、`--root` 参数传递；`build-pdf.yml` 的卷首、跨章源质检和 `mathematical-tapas-pr-qa.yml` 的333题核验入口均切换至原文件名指向归档。旧源码可从历史Git复原；质量审校记录、原数学正文、两卷TeX及PDF不动。
