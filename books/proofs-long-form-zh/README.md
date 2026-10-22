# 《证明：一本长篇数学教科书》中文译稿

- 原著：Jay Cummings，*Proofs: A Long-Form Mathematics Textbook*。
- 输入：用户提供的 330 页 PDF（扉页和目录占 4 页，正文从 PDF 第 5 页开始）。
- 结构：A4、官方 ElegantBook 4.7（2026-05-01）字体适配版、XeLaTeX；图形以可编辑的 TikZ 为主。保留 `elegantbook_upstream_original.cls` 作为未修改的官方原件，`elegantbook_legacy_compat.cls` 用于回滚，`elegant_proofs_compat.tex` 用于数学结果共享编号。
- 主文件：`main.tex`；章节：`chapters/`；图形：`figures/`。
- 进度与质检：见 `progress.md`、`quality-check.md`。
- 此仓库为 Private，不上传原著 PDF 或编译出的 PDF/ZIP。编译产物交由仓库 GitHub Actions 管理。
- 版权与使用：译稿用于私人研读、校勘与排版；不宣称拥有原书的公开发行或商业利用授权。

### 翻译原著对照与数学审读

本书虽已按官方 ElegantBook 4.7 编译并通过全书静态检查，原著逐句逐图终审仍分批推进。第一、二章的增量校勘见 [校勘报告](qa/editorial_ch01_ch02_report.md)，相应数学检查运行 `python3 qa/verify_ch01_ch02_editorial.py`。
