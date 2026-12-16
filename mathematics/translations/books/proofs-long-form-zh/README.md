# 《证明：一本长篇数学教科书》中文译稿

- 原著：Jay Cummings，*Proofs: A Long-Form Mathematics Textbook*。
- 输入：用户提供的 330 页 PDF（扉页和目录占 4 页，正文从 PDF 第 5 页开始）。
- 结构：A4、官方 ElegantBook 4.7（2026-05-01）字体适配版、XeLaTeX；图形以可编辑的 TikZ 为主。保留 `elegantbook_upstream_original.cls` 作为未修改的官方原件，`elegantbook_legacy_compat.cls` 用于回滚，`elegant_proofs_compat.tex` 用于数学结果共享编号。
- 主文件：`main.tex`；章节：`chapters/`；图形：`figures/`。
- 进度与质检：见 `progress.md`、`quality-check.md`。
- 此仓库为 Private，不上传原著 PDF 或编译出的 PDF/ZIP。编译产物交由仓库 GitHub Actions 管理。
- 版权与使用：译稿用于私人研读、校勘与排版；不宣称拥有原书的公开发行或商业利用授权。

### 翻译原著对照与数学审读

本书虽已按官方 ElegantBook 4.7 编译并通过全书静态检查，原著逐句逐图终审仍分批推进。第一、二章的增量校勘见 [校勘报告](qa/editorial-audits.md#editorial-round-01)，相应数学检查运行 `python3 qa/verify_ch01_ch02_editorial.py`。

### 逐章出版前校勘进度

前两章增量校勘参见 [第一、二章报告](qa/editorial-audits.md#editorial-round-01)，第三、四章参见 [第三、四章报告](qa/editorial-audits.md#editorial-round-02)。本轮增加独立数学回归 `python3 qa/verify_ch03_ch04_editorial.py`，并修复归纳法章原书三角形骨牌及凹多边形剖分的图义缺漏。数学有限验证、完整 PDF 编译与原文逐句人工终审是不同的验收层次。


### 逐章严格数学与原著对照（第三批）

第五、六章（PDF 159—215页）的来源数学错误与中文误译，现已专门登记在 [第五、六章校勘报告](qa/editorial-audits.md#editorial-round-03)，可复验数学及真值表检查入口为 `python3 qa/verify_ch05_ch06_editorial.py`。此次只在 GitHub 维护 LaTeX、源码质检及 CI，不在用户本地生成 PDF/ZIP。

### TeX 源码归并（2026-10-27）

第 1 章正文原 4 个分节文件现归并到 `chapters/ch01-1.tex`，第 2 章正文原 4 个分节归并为 `chapters/ch02-1.tex` 与 `chapters/ch02-3.tex`；两章习题依旧独立维护。正文内容保持原顺序，分节边界以源码注释标记，原文件可在 Git 历史检索；后续新增正文尽量以章节为单位维护。此举只做源码组织调整，不代表新的数学内容或 PDF 终审。

### 2026-10-27：章节文件统一

第 3 章正文已归并至 `chapters/ch03.tex`（原3个分节）；第 4 章正文与提示归并至 `chapters/ch04.tex`（原5个分节），两章独立的 `ch03-exercises.tex` 和 `ch04-exercises.tex` 继续保留以兼容逐题编辑质检。整书 `qa/verify_whole_book.py` 的章节识别同时兼容 `chXX.tex` 和旧 `chXX-*.tex`，源文件均保留原分节标记。


## 2026-10-29：Python 章节质检脚本无损归并

历史 `qa/verify_ch01_ch02_editorial.py` 至 `qa/verify_whole_book.py` 的12份章节/全书 QA 程序，已原样归入 `qa/verify_chapters_archive.py`（12→1）。每份原始 Git Blob SHA-1 和 UTF-8 字节数均独立保存和核对；执行时使用独立 Python 解释器，复原旧路径和 `source_fragments.py` 导入目录，原数学及语言断言未删改。原 `qa/source_fragments.py` 工具仍保持为独立文件。

使用 `python3 qa/verify_chapters_archive.py --verify-only` 核验十二份归档，`python3 qa/verify_chapters_archive.py` 顺序执行全部，或 `python3 qa/verify_chapters_archive.py verify_ch03.py` 单独执行原第3章检查。GitHub Actions 对原有每一个章节专项入口逐项改向统一脚本，仍保留原执行次序。此前文档出现的旧文件名可从 Git 历史恢复。没有更动书籍正文、图形或数学条件，实际远端 Python/LaTeX/PDF 验收仍须后续成功日志证明。

## 公共排版依赖（2026-12-16）

现行 `elegantbook.cls` 已改为指向 [根公共模板](../../../../vendor/shared-book-assets/elegantbook-56c7dc44.cls) 的相对 Git 符号链接；原类文件 Git Blob SHA `56c7dc4498983ffe55f59159edb147a754e84139` 保持一致。整理前提交 `4304ad31d5edb2391f929f1f38e5b45ce03f2a1a`。原始官方类、备用类、书稿、图形和历史质检不变（如项目原有）。Windows 检出须支持符号链接，独立分发须解引用；本次仅验证结构及类文件字节一致性，不代表重新编译通过。
