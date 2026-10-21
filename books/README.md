# 每本书的目录

将 `templates/elegantbook/` 整个复制到 `books/<book-id>/`。

每本书必须有自己的 `main.tex`。建议保存：

- `chapters/`：按章节拆分的 TeX 正文，每次只修改正在处理的章节
- `figures/`：插图，保留清晰、可追溯的命名
- `progress.md`：翻译进度、待办和当前基线提交
- `quality-check.md`：数学推导、插图、排版和术语的核验记录

书籍目录名须使用 `a-z A-Z 0-9 _ -`；禁止空格和中文，便于稳定生成自动编译产物。原始 PDF 不提交到这个仓库。
