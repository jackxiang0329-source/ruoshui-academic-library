# 《借助复数的积分：复分析初阶》中文翻译

**原著**：Aisling McCluskey、Brian McMaster, *Integration with Complex Numbers: A Primer on Complex Analysis*, Oxford University Press (2022)。ISBN 978-0-19-284607-5 / 978-0-19-284643-3；DOI 10.1093/oso/9780192846075.001.0001。

原 PDF **283 页**，含前置资料、11 章、进一步阅读与索引。本书独立放在 `books/mccluskey-mcmaster-integration-complex/`，不覆盖其他译稿。

## 已录入范围

- `frontmatter/preface.tex`：题献（PDF 第 6 页）、前言（PDF 第 8–9 页）、致授课教师（第 10 页）、致学生读者（第 11 页）中文初译。
- `chapters/ch01-background-a.tex`：第 1 章《背景知识 A：集合、数列与级数》，原 PDF **第 14–23 页**（原书印刷页 1–10）；包含 1.1–1.4 节的中文初译、定义、定理和数学公式。
- `chapters/ch02-what-are-complex-numbers.tex`、`chapters/ch02-complex-plane.tex`、`chapters/ch02-series-de-moivre.tex`、`chapters/ch02-exercises.tex`：第 2 章《复数是什么？》完整中文初译，原 PDF **第 24–53 页**，含 §2.1–2.5、17 道习题和可编辑 TikZ 图。
- `chapters/ch03-background-b.tex`：第 3 章《背景知识 B：实函数及其极限》开头，原 PDF **第 54–56 页**，含 §3.1.1–3.1.3。
- `errata.md`：原著习题 15(c) 明显错误、辐角约定等校勘记录。
- `main.tex`：独立的 XeLaTeX/ctexbook 编译入口、中文封面与可生成目录，已连接上述章节。

**尚待录入**：第 3 章 PDF 第 57 页起至第 11 章、书末进一步阅读与索引。第 2 章虽已初译入库，但尚未完成逐句终审、数学终审及整书 PDF 编译验收。**这不是全书译完或终审通过的声明。**

## 构建

```bash
cd books/mccluskey-mcmaster-integration-complex
latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

章节中文译文应对照用户提供的英文 PDF 逐页复核，重点核对公式、附注、定理条件和数学记号。译文原有表述的删节与理解疑点，后续复核需补足，不能把文本录入等同于逐句审定。

质量门槛、后续断点见 [progress.md](progress.md)、[quality-check.md](quality-check.md) 与 [errata.md](errata.md)。

**2026-10-31 第一轮说明：**本轮新增原 PDF 24–56 页的初译，下一断点是第 57 页 §3.1.4。GitHub Actions 的发现作业未启动实际编译步骤，故暂无可据以宣称编译通过的 PDF。

**权利说明：**版权与翻译权归原作者及出版社等权利人所有。此私人仓库译文仅作研究和校勘，未经许可不得公开发行。
