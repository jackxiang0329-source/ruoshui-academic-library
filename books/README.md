# 每本书的目录

**先查看 [📚 数学译著总目录](../CATALOG.md)**：提供中文书名、英文原名、作者、内容概览、当前进度与各书链接。新建书籍后必须同时注册到 [`catalog.json`](catalog.json)，运行 `python3 scripts/update_book_catalog.py` 生成索引。

将 `templates/elegantbook/` 整个复制到 `books/<book-id>/`。

每本书必须有自己的 `main.tex`。建议保存：

- `chapters/`：按章节拆分的 TeX 正文，每次只修改正在处理的章节
- `figures/`：插图，保留清晰、可追溯的命名
- `progress.md`：翻译进度、待办和当前基线提交
- `quality-check.md`：数学推导、插图、排版和术语的核验记录

书籍目录名须使用 `a-z A-Z 0-9 _ -`；禁止空格和中文，便于稳定生成自动编译产物。原始 PDF 不提交到这个仓库。

## 历史译稿整合（2026-10-26）

当前整合分支正在将 `math-book-translations` 的独立译稿统一移入本仓库：

- **原文件全量迁入**：`aksoy-real-complex-analysis-zh`、`hernandez-laszlo-galois-theory-zh`、`garding-history-of-analysis-zh`（原始文件数合计 307）。
- **编辑源码已迁，部分历史附件仍留旧库**：`rudin-principles-analysis-zh`（17/23）、`zorich-analysis-solutions-zh`（1/4）、`polya-problems-and-theorems-analysis-zh`（120/123）、`goldbach-conjecture-essays-zh`（18/19）、`analysis-limits-series-integrals-zh`（9/11）。这五本不是全文件复制完成。

八本书总共 **472 份已复制原文件 SHA 一致**；旧库 14 个目录下共有 714 份文件，剩余 242 份仍留旧库。并非所有作品在旧库与现有 10 本之间内容重复。

所有八本新增项目暂留 `.migration-pending` 文件，通用 CI 默认不选择这些书稿、也不生成自动 Release；待 TeX、PDF、独立数学审稿、中文出版和版权核验后方可解除。新加入的 `main.tex` 只是适配，不会覆盖原历史 TeX，也不保证三卷合订本已能从根目录正确复编。

具体书目当前在 [catalog.json](catalog.json) / [CATALOG.md](../CATALOG.md)，逐文件哈希和未迁附件见 [整合台账](../docs/LEGACY_TRANSLATION_MERGE_2026-10-26.md)。

历史书稿原有大小写不同的 QA/进度文件（如 Aksoy `PROGRESS.md`）继续以原文件为准，不复制重名台账。
