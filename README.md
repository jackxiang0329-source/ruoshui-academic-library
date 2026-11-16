# 三千弱水 · 数学翻译与排版仓库

**主要入口** · [双语书目](CATALOG.md) · [图书项目](books/README.md) · [翻译流程](docs/translation-workflow.md) · [全部仓库索引](https://github.com/jackxiang0329-source/math-delivery-packs/blob/main/MATH_REPOSITORIES.md)

数学分析相关的 9 套译著现于[数学分析仓库](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/translations)维护，旧项目路径保留导航和迁移前快照入口。

📚 **[数学译著中英双语目录（按中文书名、作者、学科查找）](CATALOG.md)**｜[图书元数据](books/catalog.json)

**历史译稿恢复公告（2026-10-27）**：已将 `math-book-translations` 的 **14 本历史译稿恢复至私有主分支 `main`**，与原有 10 本当时合计 **24 本**。请查看 [当时书目](https://github.com/jackxiang0329-source/ruoshui_math_tran/blob/b90c7400a468e656c205e7123c0497ecf50203f4/CATALOG.md) 和 [696/714 原始文件 SHA 核验、18 份 PDF/ZIP 缺件与恢复说明](docs/legacy-books-branch-status.md)。14 本仍全部保留 `.migration-pending`，不代表数学、编译或版权验收通过；[历史迁移分支](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/consolidation/import-legacy-books-2026-10-26) 和 [Draft PR #40](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/40) 保留用于溯源，但请勿直接以旧分支覆盖最新 `main`。

书目索引含现有译著的中英文书名、原著作者、内容简介、翻译与质检进度、源码和 PDF/PR 链接。新书录入 `books/catalog.json` 后运行 `python3 scripts/update_book_catalog.py` 更新目录；独立 CI 检查索引与图书文件夹的一致性。

这是一个用于长期维护数学书籍中文翻译、ElegantBook / LaTeX 排版、插图校对和数学质检的**私有仓库**。

## 主分支 TeX 精简实绩（2026-10-28）

按原定“先合订、再合并到主分支、避免碎片化文件”的整理目标，七本书的八个源码合订 PR 已正式 squash 合并到 `main`。GitHub 主分支完整 Git Tree 已回读核实，仓库全部 TeX **953 → 611（净减少342份）**；这不是仅存在于工作分支的计划数字。

| 书籍 | 原主分支 TeX | 现主分支 TeX | 已合并 PR |
|---|---:|---:|---|
| 《数学太空漫游》 | 212 | 147 | [#43](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/43) |
| 《应用代数》 | 112 | 22 | [#47](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/47) |
| 《数学证明：向高等数学过渡》 | 62 | 28 | [#51](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/51) |
| 《数学小品》 | 100 | 40 | [#52](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/52)、[#69](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/69) |
| 《数学图标》 | 74 | 33 | [#53](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/53) |
| 《一学期概率论教程》 | 19 | 17 | [#70](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/70) |
| 《实分析与复分析基础》 | 118 | 68 | [#60](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/60) |

合订前已分别核验原始 Git Blob SHA 与主稿输入路径；原始章节由 Git 历史和合订源码内的旧文件名/SHA 标记保留溯源。**以上仅证明源码整理已落在主分支，不等于全书数学终审、XeLaTeX 三轮或 PDF 逐页验收通过。** 近期 GitHub Actions 存在 Runner 在执行步骤前即失败的情况；构建/出版状态须以实际成功记录为准。Aksoy 的 `.migration-pending` 保持不变。后续更改应直接维护已合订的章节，不要再次按页拆散。

## 全部数学图书统一规范

本仓库以 **[数学图书翻译与出版统一执行规范](docs/math-book-quality-standard.md)** 为数学图书默认操作标准：原著完整逐项翻译、数学正确性优先、规范简体中文及术语表、TikZ/PGFPlots忠实插图、ElegantBook 4.7＋A4＋XeLaTeX、六类独立质量控制、GitHub可追溯交付和真实构建验收。项目明确的特殊要求优先。自动连续推进只在收到请求且工具/输入允许时实际执行；未通过的工作流、缺失源页和整书PDF未验收状态必须如实报告。

## 目录

- `books/<book-id>/`：每本书一个独立项目，包含 `main.tex`、`chapters/`、`figures/`、`progress.md`、`quality-check.md`。
- `templates/elegantbook/`：新书初始化模板（复制整个目录到 `books/<book-id>/`）。
- `docs/translation-workflow.md`：ChatGPT 分轮协作规范。
- `.github/workflows/build-pdf.yml`：仅针对已改动的书籍使用 XeLaTeX 编译。

## 使用方法

1. 从 `templates/elegantbook/` 复制文件到 `books/<book-id>/`（book-id 仅使用英文字母、数字、短横线和下划线）。
2. 将该书 `main.tex` 与已完成的章节、原始插图放入对应目录。
3. 每轮对话只提交改过的章节与质检记录，不上传整书 PDF 或 ZIP。
4. 提交到 `main` 后，GitHub Actions 自动编译本次改动的书籍。成功后会更新对应 Release 的 PDF。
5. 点击仓库的 `Actions` 查看编译日志，点击 `Releases` 获取已发布书籍的最新 PDF。已有 Release 的书籍，新的临时 Actions PDF 保留 3 天；尚无 Release 的书籍暂保留 14 天。连续提交时自动取消同书过时的构建任务。

## 固定下载入口

每本书（例：`math-made-visual-cn`）成功构建后，对应：

`https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/book-math-made-visual-cn-latest/math-made-visual-cn.pdf`

**注意：私有仓库的 PDF 仅授权账户可以访问；该 URL 不可作为公开直链。**

## 数据与版权

- 原版 PDF（尤其是受版权保护的扫描书籍）建议放在你自己的受控存储，不要直接提交到 Git。
- `*.pdf`、`*.zip`、`*.aux` 等新增构建产物默认被忽略；**历史上已追踪的教材插图 PDF 是编译输入，不能作为缓存删除**。整书 PDF 使用 Actions 产物和 Release 分发。
- 逐章保留数学正确性、插图、定理编号、术语统一、中文行文等质检记录。
- 不要在仓库中提交令牌、密钥或个人隐私文件。

## 长期默认协作与跨会话恢复

- **仓库规则**：先读 [AGENTS.md](AGENTS.md)，再读 [增量翻译工作流](docs/translation-workflow.md)。
- **续译质检**：从目标书 `progress.md` 与 `quality-check.md` 查找最后已核验的页/题及 commit；只修改变化章节。
- **减少无效构建**：普通书籍的 `progress.md`、质检 Markdown 报告更新不触发重编；修改 TeX / 图形 / 构建脚本才重编。Actions 手动触发时可指定 `book`（留空或 `all` 为全部普通书）。
- 即使删掉此聊天，仓库中的规则与进度依然保留；新对话应先读取以上文件，不能假定自动继承旧聊天记忆。


## 官方 ElegantBook 4.7 中文新书模板

- [中文数学教材模板（官方 4.7）](templates/elegantbook/README.md)：中文正文、官方章节与定理环境、A4 / XeLaTeX。
- [TikZ 原创数学封面](templates/elegantbook/cover-design.tex)：星轨、晶格、波纹、星图四类；书籍专属随机种子保证每本书有所不同且可复编。
- [一键初始化新书](scripts/create_book_from_elegant.py)：`python3 scripts/create_book_from_elegant.py my-book '数学新书'`。
- [Actions 四套封面构建检查](.github/workflows/elegantbook-template.yml)，构建通过后在 Actions 下载 PDF。

> 部分已有书籍仍使用旧的自制同名兼容类，需逐书迁移测试。本次不直接覆盖这些书籍的排版类，以免破坏既有内容。
