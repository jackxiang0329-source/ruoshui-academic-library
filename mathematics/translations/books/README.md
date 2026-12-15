# 每本书的目录

- [数学分析译著一览](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations)

**先查看 [📚 数学译著总目录](../CATALOG.md)**：提供中文书名、英文原名、作者、内容概览、当前进度与各书链接。新建书籍后必须同时注册到 [`catalog.json`](catalog.json)，运行 `python3 scripts/update_book_catalog.py` 生成索引。

将 `templates/elegantbook/` 整个复制到 `books/<book-id>/`。

每本书必须有自己的 `main.tex`。建议保存：

- `chapters/`：按章节拆分的 TeX 正文，每次只修改正在处理的章节
- `figures/`：插图，保留清晰、可追溯的命名
- `progress.md`：翻译进度、待办和当前基线提交
- `quality-check.md`：数学推导、插图、排版和术语的核验记录

书籍目录名须使用 `a-z A-Z 0-9 _ -`；禁止空格和中文，便于稳定生成自动编译产物。原始 PDF 不提交到这个仓库。

## 推荐的 TeX 组织方式（减少碎片）

- **每书一个编译入口**：只维护 `main.tex`；某轮独立试编的 `main_round*.tex` 不作为长期正式入口，临时样稿用 Actions Artifact 保存。
- **优先每章一个正文文件**：推荐 `chapters/ch01.tex`、`ch02.tex`；章节内用 `\\section`、`\\subsection` 组织，不必每个小节拆一个文件。
- **大章允许合理分节**：多个作者并行、单章内容过长或独立数学测试依赖固定源文件路径时，仍可按小节拆分；不要为追求文件最少而损坏编译和 QA。
- **TikZ 图形可独立保存**：仅保留需要复用、单独校对、预加载宏定义或适合单独维护的插图源码。
- **合并必须同时检查**：保持原始章节/题号顺序、`\\input`/`\\include` 引用、相对路径、交叉引用与章节质检脚本；只删已确认不再引用的文件，历史通过 Git 提交追溯。
