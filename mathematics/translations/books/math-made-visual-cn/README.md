# 《数学可视化：用图像理解数学》中文翻译工程

原著：Claudi Alsina、Roger B. Nelsen，*Math Made Visual: Creating Images for Understanding Mathematics*（MAA, 2006）。

**状态：8/8 轮翻译编排与最终6轮专项质检均已完成源码核对，GitHub持续编译维护。** 已完成挑战题对应、插图目录、参考文献、索引、主要数学更正及自动化完整性检查；但未进行250组插图在中文版PDF上的逐像素对照，也不等于每题所有可能的独立数学证明都已穷尽验证。无公开发行授权。

- `main.tex`：引言、第一部分第 1—20 章、第二部分课堂可视化、第三部分挑战题提示与解答、参考文献、主题索引及作者说明。
- `chapters/`：各章可直接编辑的中文 LaTeX 正文。
- `elegantbook.cls`：自包含的 ElegantBook **风格**兼容实现（基于 ctexbook；不是官方 ElegantBook）。
- `figure-assets/`：250 组原书矢量插图的 17 个归档分段，已直接保存在 GitHub；不是原书的整本 PDF。
- `restore_figures.sh`：自动验算 SHA-256、还原 `figures/*.pdf` 并核对数量；GitHub Actions 已自动执行。
- `compile.sh`：从仓库克隆后也可自动恢复插图、三轮 XeLaTeX 编译。
- [第7—8轮原始报告合订](qa/translation-rounds-7-8.md)：第八轮翻译阶段的历史记录；`quality-check.md`、`progress.md`：六轮专项质检、已验证的修订与明确的审核边界。

## 云端使用（推荐，不占用你的电脑存储）

对 `books/math-made-visual-cn/` 中的源码提交修改后，仓库的 [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/workflows/build-pdf.yml) 自动解包矢量插图、安装中文字体、编译 A4 PDF，再发布到固定的 [Release](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/book-math-made-visual-cn-latest)：

`https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/book-math-made-visual-cn-latest/math-made-visual-cn.pdf`

项目是**私有仓库**；只有有权限的账号能查看源文件或 Release 文件。本仓库不将历轮生成的 PDF、原书扫描 PDF 或压缩交付包纳入版本控制。

## 原书和翻译说明

原版图示仍保留部分原有字母与数学标识。书后主题索引标出的页码为**原著页码**；提供的 190 页原书 PDF 缺少原目录列出的作者简介页，因此作者资料据原书其他页面整理，未补造缺页内容。

原书及插图仍受版权保护；此处的译稿与图示用于个人学习、对照校订、非公开版本维护和排版研究，并不表示已获得公开传播、改编出版或商业发行许可。

## GitHub 自动源码质检

`restore_figures.sh` 在还原、校验250组插图后，先运行无损归档入口 `validate_source_and_figures_archive.py` 中六份原始源文件、图册、文献索引、术语与整书结构检查，再运行原有 `validate_strict_final_crosscheck.py`、`validate_strict_math_archive.py` 及独立 `validate_hexominoes.py`。这些程序检查全书章节、102道挑战题和101个解答标题（含10.5—10.6合并题）、图号与文件、图形裁切清单、156条参考文献及293个中文索引词目，并独立枚举35种六连方及11种立方体展开图。通过静态检查和XeLaTeX编译并不等于完成PDF页面逐页视觉质检。

## 2026-10-29：书末三件套无损合订

原 `chapters/references.tex`、`chapters/index_original.tex` 与 `chapters/authors.tex` 按原样顺序归并为 `chapters/backmatter-combined.tex`，原 UTF-8 源字节及 Git blob SHA 全部记录在每段边界。书籍TeX由28降为26，主入口引用27降为25；独立章节、250幅图的素材和102道挑战题完全不改。使用 `python3 qa_backmatter_archive.py` 验证旧Git哈希及可逆性，原有5个依赖旧路径的QA脚本改为恢复原片段后继续检查；完整编译和PDF逐页审校不在本次完成范围内。


## 2026-10-29：五个分段严格数学回归无损合并

将第1—4、5—8、9—12、13—16、17—20章对应的五份Python精确数学检查完整原文归并为 `validate_strict_math_archive.py`（5→1、净减4个仓库文件）。原程序、Git blob SHA-1 和 UTF-8字节数均留存于归档入口；独立Python子进程依原顺序执行所有旧数学断言，覆盖历史有理数、组合计数、精确铺砌及几何计算而不改动试题、翻译、TeX和图片。构建前由 `restore_figures.sh` 依次运行 `python3 validate_strict_math_archive.py --verify-only` 与 `python3 validate_strict_math_archive.py`，可以用原文件名作为位置参数仅运行该项。原始零散脚本可从Git历史恢复。源码无损核对不等于整书数学、原文插图或出版级PDF验收通过。


## 2026-10-29：六份源码、插图目录和术语质检无损归档

原 `validate_sources.py`、`validate_part1_figures.py`、`validate_parts2_3_figures.py`、`validate_bibliography_index.py`、`validate_final_book.py`、`validate_terminology.py` 的全部原始Python代码逐字归入 `validate_source_and_figures_archive.py`，保留各自Git Blob SHA-1、UTF-8字节数、历史文件名，**6→1、减少5份实际文件**。恢复250张图后，`restore_figures.sh` 先执行 `python3 validate_source_and_figures_archive.py --verify-only`，再按原顺序在独立子进程中执行全部六项；旧名也可以作为位置参数进行单项复测。原 `validate_strict_final_crosscheck.py`、数学QA五组归档、六连方枚举及PDF核验仍独立执行。没有因归并而放松图像、数学或出版QA条件；此次仅提交源码，并未完成新增PDF逐页校验。

## 公共排版依赖（2026-12-16）

现行 `elegantbook.cls` 已改为指向 [根公共模板](../../../../vendor/shared-book-assets/elegantbook-bc8e21a0.cls) 的相对 Git 符号链接；原类文件 Git Blob SHA `bc8e21a0096b047c03a01810d9091dd4bc7212fa` 保持一致。整理前提交 `4304ad31d5edb2391f929f1f38e5b45ce03f2a1a`。原始官方类、备用类、书稿、图形和历史质检不变（如项目原有）。Windows 检出须支持符号链接，独立分发须解引用；本次仅验证结构及类文件字节一致性，不代表重新编译通过。
