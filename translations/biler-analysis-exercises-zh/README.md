# 数学分析习题集

- 来源：`math-book-translations/图书翻译/数学分析习题集【Piotr Biler】/`。
- 原 Git 子树 SHA：`8016216df939040b59e3b1ff336001c0a45cd8e2`。
- 源项目原始文件：25；本分支已核对原文件 SHA：24；未迁：1 份历史 PDF。
- 主编译入口：`main.tex` 调用原独立文稿 `数学分析习题集【Piotr Biler】.tex`，不改写原文。
- 状态：仅完成原文件级校验；出版社排印、数学逐项终校、授权核查及真实 XeLaTeX/PDF 审核尚未通过。
- `.migration-pending` 门禁在人工终验前保持。

保留旧仓库及 Git 历史，不删除原 PDF，不在未审核前发布译著。

## 2026-10-28 无损合订

原`chapters/frontmatter.tex`、`translator.tex`、`preface.tex`合为`chapters/frontmatter-combined.tex`；原`bibliography.tex`、`index.tex`合为`chapters/backmatter-combined.tex`。本书TeX由18降至15，原编排次序和完整原UTF-8内容、Git SHA及原字节长度均逐段保留；正文9章、参考答案、索引词条与排印主入口不改。中央门禁：`python3 scripts/verify_lossless_book_bundles.py`（仓库根目录）。保留`.migration-pending`，仍需整书XeLaTeX/PDF与数学翻译终审。
