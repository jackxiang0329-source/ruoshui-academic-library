# 三千弱水 · 数学翻译与排版仓库

📚 **[数学译著中英双语目录（按中文书名、作者、学科查找）](CATALOG.md)**｜[图书元数据](books/catalog.json)

书目索引含现有译著的中英文书名、原著作者、内容简介、翻译与质检进度、源码和 PDF/PR 链接。新书录入 `books/catalog.json` 后运行 `python3 scripts/update_book_catalog.py` 更新目录；独立 CI 检查索引与图书文件夹的一致性。

这是一个用于长期维护数学书籍中文翻译、ElegantBook / LaTeX 排版、插图校对和数学质检的**私有仓库**。

## 历史数学译著整合（PR #40，尚未合并）

- [整合PR #40](https://github.com/jackxiang0329-source/math_tran/pull/40) 在 `consolidation/import-legacy-books-2026-10-26` 分支统一归类旧私有仓库 `math-book-translations` 的14个图书工程；**该分支**的目录现有24本，主分支不应被误报为已包含这14本。
- 旧库图书目录714份原始文件中，696份已迁入并按来源Git blob SHA核验；18份历史PDF/ZIP（17 PDF、1 ZIP，约40.50 MiB）仍在原私有仓库。额外6份仓库根部文件也已全部逐SHA复制到 `docs/legacy-source-snapshot/`，其中包括418,700字节的贝尔科维奇历史bundle。整个旧仓库共720份追踪文件，**目前702份已迁入、18份PDF/ZIP尚未迁入**；两条旧Git历史分支也尚未完整镜像归档。
- **计划删除旧库前必读：** [完整归档与删除安全检查](docs/legacy-source-snapshot/RETIREMENT_CHECKLIST.md)；在获得源/目标仓库Git授权的终端（可用Codespaces）运行 `bash scripts/archive_legacy_source_to_math_tran.sh`，将全部旧提交历史、两个分支及19份二进制按原SHA封存在新仓库专用archive分支。**脚本已提交但尚未执行；不能删除旧库。**
- 全部14本保留 `.migration-pending`，因此不进入通用PDF自动发布名单；**迁入源码不等于全书数学、中文、图片、版权或XeLaTeX出版验收通过**。
- **CI待解决：** [Issue #41](https://github.com/jackxiang0329-source/math_tran/issues/41)；最小 `ubuntu-latest` runner-smoke 和目录检查均在零步骤时失败，不能视为代码测试通过。
- [逐书迁移与缺件台账](docs/LEGACY_TRANSLATION_MERGE_2026-10-26.md) · [TeX依赖审计（14本、432份TeX、469处引用）](docs/LEGACY_TEX_DEPENDENCY_PREFLIGHT_2026-10-26.md) · [机读汇总](docs/legacy-translation-inventory-2026-10-26.json) · [逐文件SHA清单](docs/legacy-translation-blobs-2026-10-26.json)。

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
4. 提交到 `main` 后，GitHub Actions 自动编译本次改动的书籍。成功后会更新对应 Release 的 PDF（`mooculus-calculus-zh` 使用独立的六轮数学质检工作流，暂由 Actions 产物提供 PDF）。
5. 点击仓库的 `Actions` 查看编译日志，点击 `Releases` 获取已发布书籍的最新 PDF。已有 Release 的书籍，新的临时 Actions PDF 保留 3 天；尚无 Release 的书籍暂保留 14 天。连续提交时自动取消同书过时的构建任务。

## 固定下载入口

每本书（例：`calculus-cn`）成功构建后，对应：

`https://github.com/jackxiang0329-source/math_tran/releases/download/book-calculus-cn-latest/calculus-cn.pdf`

**注意：私有仓库的 PDF 仅授权账户可以访问；该 URL 不可作为公开直链。**

## 数据与版权

- 原版 PDF（尤其是受版权保护的扫描书籍）建议放在你自己的受控存储，不要直接提交到 Git。
- `*.pdf`、`*.zip`、`*.aux` 等文件被忽略，PDF 使用 Actions 产物和 Release 分发。
- 逐章保留数学正确性、插图、定理编号、术语统一、中文行文等质检记录。
- 不要在仓库中提交令牌、密钥或个人隐私文件。

## 长期默认协作与跨会话恢复

- **仓库规则**：先读 [AGENTS.md](AGENTS.md)，再读 [增量翻译工作流](docs/translation-workflow.md)。
- **续译质检**：从目标书 `progress.md` 与 `quality-check.md` 查找最后已核验的页/题及 commit；只修改变化章节。
- **减少无效构建**：普通书籍的 `progress.md`、质检 Markdown 报告更新不触发重编；修改 TeX / 图形 / 构建脚本才重编。Actions 手动触发时可指定 `book`（留空或 `all` 为全部普通书）。
- **分书管控**：`mooculus-calculus-zh` 使用独立严格质检工作流，不被普通增量编译绕过。
- 即使删掉此聊天，仓库中的规则与进度依然保留；新对话应先读取以上文件，不能假定自动继承旧聊天记忆。


## 官方 ElegantBook 4.7 中文新书模板

- [中文数学教材模板（官方 4.7）](templates/elegantbook/README.md)：中文正文、官方章节与定理环境、A4 / XeLaTeX。
- [TikZ 原创数学封面](templates/elegantbook/cover-design.tex)：星轨、晶格、波纹、星图四类；书籍专属随机种子保证每本书有所不同且可复编。
- [一键初始化新书](scripts/create_book_from_elegant.py)：`python3 scripts/create_book_from_elegant.py my-book '数学新书'`。
- [Actions 四套封面构建检查](.github/workflows/elegantbook-template.yml)，构建通过后在 Actions 下载 PDF。

> 部分已有书籍仍使用旧的自制同名兼容类，需逐书迁移测试。本次不直接覆盖这些书籍的排版类，以免破坏既有内容。
