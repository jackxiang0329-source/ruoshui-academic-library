# 大学生数学奥林匹克竞赛题集

- 来源：`math-book-translations/图书翻译/贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）/`。
- 原 Git 子树 SHA：`fb0add1f701503fbae225212cf57e8ead0cec10c`。
- 源项目原始文件：30；本分支已核对原文件 SHA：29；未迁：1 份历史 PDF。
- 主编译入口：`main.tex` 调用原独立文稿 `Berkovich.tex`，不改写原文。
- 状态：仅完成原文件级校验；出版社排印、数学逐项终校、授权核查及真实 XeLaTeX/PDF 审核尚未通过。
- `.migration-pending` 门禁在人工终验前保持。

保留旧仓库及 Git 历史，不删除原 PDF，不在未审核前发布译著。

## 2026-10-28 无损合订

原`preface_trans.tex`、`intro_trans.tex`、`advice_trans.tex`三个卷首模块按主稿顺序合入`chapters/frontmatter-combined.tex`，本书TeX由16降至14；前十章竞赛题、提示与解答及`refs_trans.tex`完全保留。三份原文均按原UTF-8字节与Git SHA逐段归档，兼容原本无末尾换行的源码。源文件门禁：`python3 scripts/verify_lossless_book_bundles.py`。`.migration-pending`不撤销，数学及PDF最终质量验收尚未完成。
