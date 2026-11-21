# 差分方程：理论、应用与进阶专题（第三版）

Ronald E. Mickens，*Difference Equations: Theory, Applications and Advanced Topics*，CRC Press，2015，电子版 ISBN 978-1-4822-3079-6。

## 项目入口

- [ElegantBook 4.7 主文件](main.tex)（XeLaTeX，A4）；[章节译稿](chapters/)；[章节内 TikZ 插图](chapters/) · [PNG 图像](figures/)；[原著目录、图表与前言](frontmatter.tex)。
- [术语表](terminology.md) · [翻译进度](progress.md) · [严格质检记录](quality-check.md)。
- [两书编译及交付状态](../../docs/difference-equations-compile-status.md) · [数学翻译仓库历史 Releases](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases)。

## 译校状态

原著 71 个一级节的双语目录、54 条图目录、9 条表目录，57/57 条参考书目已附中文检索题名；跨页英文断词已初步订正。数学正确性、原文比对与全书视觉排版仍须持续终审。

第 33 批使用原有 ElegantBook 类在独立 XeLaTeX 环境实际编出 **325 页**的 A4 校阅 PDF；**当前 GitHub `main` 尚未收录该二进制成品**，具体 SHA-256 与编译记录见上方状态文档。工作树中已移除第 27/31 批冗余短版预览，历史内容可通过 Git 记录恢复。

## 构建（仓库根目录）

```sh
python3 scripts/verify_difference_books.py
python3 scripts/test_difference_math_batch32.py -v
python3 scripts/build_difference_books.py --book mickens-difference-equations-zh
```

要求安装 TeX Live / `xelatex` / `latexmk`、Noto CJK 与 TeX Gyre 字体、BibLaTeX、ElegantBook 所需宏包，以及 `pdfinfo` 或 `pypdf`。完整输出仅为 `books/mickens-difference-equations-zh/builds/full-elegantbook.pdf`（及 `.sha256`）；`builds/` 可由脚本自动创建。通过验收且需要提交 PDF 时，另执行脚本的 `--push` 参数。不要将历史短版预览视为全书。

第 7 章的两张经济学表格（表 7.1 与表 7.2）现完整保存在[经济学章节](chapters/chapter-07.tex)，无需独立的 `tables/` 文件夹。

## TeX 文件合并（2026-11-21）

目前每章仅一个正文 `chapters/chapter-XX.tex`，全部 TikZ 图源、独立分节与跨节数学段落已内联，不再保留零散的 `figures/*.tex`。本书现在共有 **14 个 TeX 文件**、9 个章节正文入口；原拆分源码可按文中的 `% ===== BEGIN ... =====` 标记和 Git 历史追溯。完整 PDF 需要在本次合并后重新编译验收。
