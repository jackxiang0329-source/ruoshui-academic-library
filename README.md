# 三千弱水 · 数学翻译与排版仓库

这是一个用于长期维护数学书籍中文翻译、ElegantBook / LaTeX 排版、插图校对和数学质检的**私有仓库**。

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
