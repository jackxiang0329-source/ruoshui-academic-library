# 差分方程：理论、应用与进阶专题（第三版）

Ronald E. Mickens 著，*Difference Equations: Theory, Applications and Advanced Topics*，CRC Press，2015 年，电子版 ISBN 978-1-4822-3079-6。

[第二十六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/mickens-difference-equations-zh.pdf) · [第二十五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-25/mickens-difference-equations-zh.pdf) · [第二十四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-24/mickens-difference-equations-zh.pdf) · [第二十三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-23/mickens-difference-equations-zh.pdf) · [第二十二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-22/mickens-difference-equations-zh.pdf) · [第二十一批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-21/mickens-difference-equations-zh.pdf) · [第二十批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-20/mickens-difference-equations-zh.pdf) · [第十九批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-19/mickens-difference-equations-zh.pdf) · [第十八批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-18/mickens-difference-equations-zh.pdf) · [第十七批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-17/mickens-difference-equations-zh.pdf) · [第十六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-16/mickens-difference-equations-zh.pdf) · [第十五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-15/mickens-difference-equations-zh.pdf) · [第十四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-14/mickens-difference-equations-zh.pdf) · [第十三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-13/mickens-difference-equations-zh.pdf) · [第十二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-12/mickens-difference-equations-zh.pdf) · [第十一批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-11/mickens-difference-equations-zh.pdf) · [第十批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-10/mickens-difference-equations-zh.pdf) · [第九批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-09/mickens-difference-equations-zh.pdf) · [第八批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-08/mickens-difference-equations-zh.pdf) · [第七批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-07/mickens-difference-equations-zh.pdf) · [第六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-06/mickens-difference-equations-zh.pdf) · [第五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-05/mickens-difference-equations-zh.pdf) · [第四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-04/mickens-difference-equations-zh.pdf) · [第三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-03/mickens-difference-equations-zh.pdf) · [第二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-02/mickens-difference-equations-zh.pdf) · [首批译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-01/mickens-difference-equations-zh.pdf) · [翻译主稿](main.tex) · [翻译进度](progress.md) · [校核记录](quality-check.md) · [术语表](terminology.md)

使用 TeX Live 的 XeLaTeX 编译。安装中文字体 Noto CJK 或 TeX Live Fandol，并在本目录运行：

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

原著印页与上传 PDF 页序见进度台账。正文保留原书编号。

## 第二十七批增量材料

- [原著附录 A–H 中文译稿](chapters/appendix-useful-relations.tex)（印页 515–522）
- [参考书目 57 条](chapters/bibliography-original.tex)（印页 523–526）
- [A4 PDF 增量预览](builds/batch27-incremental-ctexbook.pdf)（12 页，仅本批内容；临时 `ctexbook` 编译，**不是**ElegantBook全书累积构建）

原有 `main.tex` 已接入本批源码；依原仓库 `elegantbook.cls` 构建累积书稿的远端 Actions 仍需成功运行及QA确认。


## 第29批更新

- [原著出版信息](frontmatter/bibliographic-note.tex)；[原著图表目录（中文译录）](frontmatter/original-figure-table-lists.tex)，其中图 54 项、表 9 项，均保留原著印页。
- 图表目录补全不等于图形视觉校验通过；两书的 [独立 ElegantBook 编译流程](../../.github/workflows/build-difference-books.yml) 必须实际运行成功后方可将 PDF 标作本轮完整成果。


第30批新增 [原著章节目录英汉对照](frontmatter/original-contents-concordance.tex)（71 个一级节），保留原著印页及英语题名；主稿仍为 ElegantBook。


## 第30批：可复现的完整 ElegantBook 编译

当 GitHub Actions 无法启动执行步骤时，可从仓库根目录使用 Python、完整 TeX Live 和 XeLaTeX 构建，`python scripts/build_difference_books.py`。脚本先检查 2 本书的源码引用，逐本运行 `latexmk -xelatex`，并验证 PDF 为至少 100 页的 A4 纵向文件，产生 `builds/full-elegantbook.pdf` 和 SHA-256 校验值。需安装 `pdfinfo`（Poppler）或 `pypdf`。只有需要将实际编译并验收的文件提交至 GitHub 时，才在干净的 `main` 分支运行 `python scripts/build_difference_books.py --push`。该脚本不会绕过编译或把临时预览冒充全书 PDF。


第31批完成书末参考文献全条目中英检索译名（0）。可从 `builds/batch31-bibliography-elegantbook.tex` 使用 ElegantBook XeLaTeX 编译校阅版；正式全书仍使用 `main.tex`。已检查源码中的条目计数，但尚无第31批 PDF 成功构建证据。


### 第32批更新：参考书目原版断词修订

57 条书目恢复 12 处 PDF 原版换行造成的错误断词，不改英文原著题名和中文检索译名配对数。
