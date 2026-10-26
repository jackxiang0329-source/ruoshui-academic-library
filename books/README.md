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

此分支新引入 `aksoy-real-complex-analysis-zh` 与 `hernandez-laszlo-galois-theory-zh`，与其他书稿并列管理，不混入既有章节。
历史项目若有既存的大写 `PROGRESS.md` 或特殊名称的质量台账，应在 `catalog.json` 的 `progress_path`、`qa_path` 指向**原文件**；不要另建一份容易失同步的同义副本。
Aksoy 的统一 `main.tex` 为对 `aksoy_main.tex` 的极薄适配，后者及所有原始文件均保留原 Git SHA。迁移证据与其余待迁 12 本详见 [整合台账](../docs/LEGACY_TRANSLATION_MERGE_2026-10-26.md)。整书编译、数学审查和版权授权仍需单独验收。
