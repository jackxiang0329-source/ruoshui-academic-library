# 《哥德巴赫猜想：选论》

原著 Michael Th. Rassias，*Goldbach's Problem: Selected Topics*（Springer, 2017）。此工程从 `math-book-translations/图书翻译/哥德巴赫猜想：选论/` 无损复制 18/19 份原文件，TeX、TikZ/排版类、图片等保持原始路径及 Git SHA。唯一未迁文件是 `哥德巴赫猜想：选论.pdf`（1,247,752 字节），仍在旧仓库。

`main.tex` 仅作统一构建入口，原主文件为 `哥德巴赫猜想：选论.tex`。迁移并非完整 PDF 复编、数学证明终审、中文出版润色或版权授权通过。[进度](progress.md) · [质量状态](quality-check.md)。

## 2026-10-28 章节源文件合订（待验证分支）

- 第4章原 `ch4a.tex`、`ch4b.tex`、`ch4c.tex` 依照 `content.tex` 顺序整合为 `ch04.tex`，保留“引言—孤立剩余类的构造—圆法”三个原有节及数学原文；本书 TeX **14 → 12**。
- 通过 `qa_consolidation_manifest.json` 保留三段原始 Git blob SHA 与字节数，并用 `python3 qa_verify_consolidation.py` 检查源码完整性和主文件输入。
- 本轮没有改动定理数学内容。实际 XeLaTeX、PDF、翻译/证明与许可审查仍未确认，原有发布限制保持。
