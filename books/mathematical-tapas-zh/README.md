# 《数学小品》中文合订本 / Mathematical Tapas

原著：Jean-Baptiste Hiriart-Urruty，*Mathematical Tapas*, Volume 1（Springer, 2016）与 Volume 2（Springer, 2017）。本仓库为私人研读、翻译及校勘工程；原著受版权保护，**未取得公开出版或商业传播授权**。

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
