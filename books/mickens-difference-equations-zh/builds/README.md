# 第27批增量校阅版

本目录的 [PDF](batch27-incremental-ctexbook.pdf) 仅包含原印 pp.515–526 的附录A–H及参考文献，并非全书 PDF。

编译前提：TeX Live / XeLaTeX、ctexbook、amsmath、enumitem。**在本书目录根目录**运行：

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error builds/batch27-preview.tex
```

PDF SHA-256: `c07bc7a5660c33686b289629e6c6ddd4b06bd35f00180816103d42dce3681bf8`。编译输出字节可能因TeX环境而不同。此前所有章节仍由本书根目录的 `main.tex` 与 `elegantbook.cls` 负责累积编译；仓库自动构建目前未通过。


- 第31批双语参考文献独立 ElegantBook 入口：`batch31-bibliography-elegantbook.tex`。在书籍根目录执行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=builds builds/batch31-bibliography-elegantbook.tex`。该 PDF 仅含书目，不是完整译稿；正式完整书稿仍从 `main.tex` 编译。
