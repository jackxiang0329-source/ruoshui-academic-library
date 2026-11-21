# 差分方程导论（第三版）

Saber Elaydi 著，*An Introduction to Difference Equations*，Springer，2005 年，ISBN 0-387-23059-9。

[第二十六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/elaydi-difference-equations-zh.pdf) · [第二十五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-25/elaydi-difference-equations-zh.pdf) · [第二十四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-24/elaydi-difference-equations-zh.pdf) · [第二十三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-23/elaydi-difference-equations-zh.pdf) · [第二十二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-22/elaydi-difference-equations-zh.pdf) · [第二十一批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-21/elaydi-difference-equations-zh.pdf) · [第二十批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-20/elaydi-difference-equations-zh.pdf) · [第十九批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-19/elaydi-difference-equations-zh.pdf) · [第十八批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-18/elaydi-difference-equations-zh.pdf) · [第十七批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-17/elaydi-difference-equations-zh.pdf) · [第十六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-16/elaydi-difference-equations-zh.pdf) · [第十五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-15/elaydi-difference-equations-zh.pdf) · [第十四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-14/elaydi-difference-equations-zh.pdf) · [第十三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-13/elaydi-difference-equations-zh.pdf) · [第十二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-12/elaydi-difference-equations-zh.pdf) · [第十一批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-11/elaydi-difference-equations-zh.pdf) · [第十批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-10/elaydi-difference-equations-zh.pdf) · [第九批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-09/elaydi-difference-equations-zh.pdf) · [第八批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-08/elaydi-difference-equations-zh.pdf) · [第七批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-07/elaydi-difference-equations-zh.pdf) · [第六批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-06/elaydi-difference-equations-zh.pdf) · [第五批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-05/elaydi-difference-equations-zh.pdf) · [第四批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-04/elaydi-difference-equations-zh.pdf) · [第三批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-03/elaydi-difference-equations-zh.pdf) · [第二批累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-02/elaydi-difference-equations-zh.pdf) · [首批译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-01/elaydi-difference-equations-zh.pdf) · [翻译主稿](main.tex) · [翻译进度](progress.md) · [校核记录](quality-check.md) · [术语表](terminology.md)

使用 TeX Live 的 XeLaTeX 编译。安装中文字体 Noto CJK 或 TeX Live Fandol，并在本目录运行：

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

原著印页与上传 PDF 页序见进度台账。正文保留原书编号。

## 第二十七批增量材料

- [Maple 程序中文译校](chapters/maple-programs.tex)（印页 517–522，程序需 Maple 实机验收）
- [参考文献 148 条](chapters/references-original.tex)（印页 523–529，原文题录保留）
- [A4 PDF 增量预览](builds/batch27-incremental-ctexbook.pdf)（15 页，仅本批内容；临时 `ctexbook` 编译，**不是**ElegantBook全书累积构建）

原有 `main.tex` 已将本批 `.tex` 接入；需在完整仓库及其 `elegantbook.cls` 环境中执行 XeLaTeX 生成新的累积书稿。GitHub Actions 结果独立核验。


## 第二十八批：原著主题索引

- [中英对照索引源码](chapters/index-zh-english.tex)：原书印页 531–539，共 702 条英文原词索引，645 条附中文初译；其余词目保留英文待译校。
- 已接入 `main.tex`（ElegantBook 4.7 / XeLaTeX），并明确区分**原书印页**与中文 PDF 页码。原始索引的符号、数字、断行仍待最终图文复审。
- 本次尚没有验收通过的完整 ElegantBook PDF；若 GitHub Actions 未运行成功，不应将此前增量 `ctexbook` 预览当作本次成品。


## 第29批更新

- [原著书目信息](frontmatter/bibliographic-note.tex) 已按原著第三版版权页补入 ElegantBook 主稿。
- [中英对照主题索引](chapters/index-zh-english.tex) 共 702 条，684 条有中文初译/标注；余 18 条专名暂留原文。
- 两本书的 [独立 ElegantBook 编译流程](../../.github/workflows/build-difference-books.yml) 支持每次 push 后编译正式完整 PDF，只有工作流成功才视为已构建。


第30批新增 [原著章节目录英汉对照](frontmatter/original-contents-concordance.tex)（61 个一级节）；跨页符号表已改用 `longtable`，保留 ElegantBook 主稿。


## 第30批：可复现的完整 ElegantBook 编译

当 GitHub Actions 无法启动执行步骤时，可从仓库根目录使用 Python、完整 TeX Live 和 XeLaTeX 构建，`python scripts/build_difference_books.py`。脚本先检查 2 本书的源码引用，逐本运行 `latexmk -xelatex`，并验证 PDF 为至少 100 页的 A4 纵向文件，产生 `builds/full-elegantbook.pdf` 和 SHA-256 校验值。需安装 `pdfinfo`（Poppler）或 `pypdf`。只有需要将实际编译并验收的文件提交至 GitHub 时，才在干净的 `main` 分支运行 `python scripts/build_difference_books.py --push`。该脚本不会绕过编译或把临时预览冒充全书 PDF。


第31批完成书末参考文献全条目中英检索译名（0）。可从 `builds/batch31-bibliography-elegantbook.tex` 使用 ElegantBook XeLaTeX 编译校阅版；正式全书仍使用 `main.tex`。已检查源码中的条目计数，但尚无第31批 PDF 成功构建证据。


### 第32批更新：索引首轮全覆盖

主题索引 702 条现均有中文对应，其中原未译 17 个人名为标注“暂译”的待终审译音；详细记录见 `quality-check.md`。
