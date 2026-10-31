# 《借助复数的积分：复分析初阶》中文翻译

**原著**：Aisling McCluskey、Brian McMaster, *Integration with Complex Numbers: A Primer on Complex Analysis*, Oxford University Press (2022)。ISBN 978-0-19-284607-5 / 978-0-19-284643-3；DOI 10.1093/oso/9780192846075.001.0001。

原 PDF **283 页**，含前置资料、11 章、进一步阅读与索引。本书独立放在 `books/mccluskey-mcmaster-integration-complex/`，不覆盖其他译稿。

## 已录入范围

- `frontmatter/preface.tex`：题献（PDF 第 6 页）、前言（PDF 第 8–9 页）、致授课教师（第 10 页）、致学生读者（第 11 页）中文初译。
- `chapters/ch01-background-a.tex`：第 1 章《背景知识 A：集合、数列与级数》，原 PDF **第 14–23 页**（原书印刷页 1–10）；包含 1.1–1.4 节的中文初译、定义、定理和数学公式。
- `main.tex`：独立的 XeLaTeX/ctexbook 编译入口、中文封面与可生成目录。

**未录入**：第 2–11 章；书末进一步阅读与索引。**这不是全书译完或终审通过的声明。**

## 构建

```bash
cd books/mccluskey-mcmaster-integration-complex
latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

章节中文译文应对照用户提供的英文 PDF 逐页复核，重点核对公式、附注、定理条件和数学记号。译文原有表述的删节与理解疑点，后续复核需补足，不能把文本录入等同于逐句审定。

质量门槛、后续断点见 [progress.md](progress.md) 与 [quality-check.md](quality-check.md)。

**权利说明：**版权与翻译权归原作者及出版社等权利人所有。此私人仓库译文仅作研究和校勘，未经许可不得公开发行。
