# 数学分析中的典型问题与方法

[最新逐题质检](QA-CH07-01-01-15.md)：本批核对7.1.1–7.1.15共15题，下一题7.1.16。本节其余题和未审正文仍待核。PDF未重编。

[前批逐题质检](QA-CH06-01.md)：补核§6.1全部23题；第六章114道单元题来源映射齐备，下一单元7.1.1。正文未全部来源核对。PDF未重编。

[前批逐题质检](QA-CH06-05.md)：本批核对§6.5五道单元题及两道正文题；下一步补核§6.1来源。PDF未重编。

[前批逐题质检](QA-CH06-04.md)：本批完成6.4.1–6.4.25共25题，下一单元6.5.1；§6.1来源核对仍待补。PDF未重编。

[前批逐题质检](QA-CH06-03.md)：本批完成 6.3.1–6.3.37，下一单元从 6.4.1 继续；§6.1 来源对照仍待补。本次未重编 PDF。

[前批逐题质检](QA-CH06-02.md)：本批完成单元练习 6.2.1–6.2.24 原页与证明核对；下一单元为 6.3.1，§6.1 原页核对仍待进行。本次修改尚未重编 PDF。

[当前推进与断点](../../docs/CONTINUE.md) · [2026-11-18 证明校读](REVIEW-2026-11-18.md)

据裴礼文著《数学分析中的典型问题与方法》第 3 版（高等教育出版社，2021 年）整理。题面沿用原书编号，各小问保留在原大题内，题面后紧接完整解析。版式采用仓库的 ElegantBook 4.7、讲义的青色题框、解析样式及共用封面。

- [LaTeX 主文件](main.tex) · [第 1 章](ch01.tex) · [第 2 章](ch02.tex) · [第 3 章](ch03.tex) · [第 4 章](ch04.tex) · [第 5 章](ch05.tex) · [第 6 章](ch06.tex) · [第 7 章](ch07.tex) · [题解 PDF](solutions.pdf)
- [录入进度与 OCR 定位](PROGRESS.md) · [题面与解析勘误](ERRATA.md)
- [§5.4 Fourier 级数续录](SOURCE-CHECK-CH05-04.md) · [§5.3 幂级数续录](SOURCE-CHECK-CH05-03.md) · [§5.2 函数项级数续录](SOURCE-CHECK-CH05-02.md) · [§5.1 数项级数续录](SOURCE-CHECK-CH05-01.md) · [§4.4–§4.5 续录与扫描核对](SOURCE-CHECK-CH04-04-05.md) · [§4.3 定积分续录与扫描核对](SOURCE-CHECK-CH04-03.md) · [导数综合与定积分续录](SOURCE-CHECK-CH03-04.md) · [第 3 章续录与扫描核对](SOURCE-CHECK-CH03.md) · [前批补录与扫描核对](SOURCE-CHECK-2026-11-17.md) · [上轮质检记录](QA-2026-11-17.md) · [结构核验结果](structure-report.json) · [覆盖检查脚本](check_structure.py)

全书 7 章的单元练习均已录入，共 694 道编号题及 636 道正文练习、思考、类题、应用题与例题补证，均附解析。

在仓库根目录运行以下命令。

```sh
python3 books/typical-problems-methods/check_structure.py
make typical-problems-methods
```

源码更新后，[专用构建流程](../../.github/workflows/typical-problems-methods.yml)先检查全部 36 小节和全部题解的结构，再编译完整书稿。只有编译成功且源分支未推进，才自动更新 `solutions.pdf`。构建产物保留 PDF 和编译日志。数学证明、原书题面与逐页版式仍需人工复审，结构检查不代替这些工作。

编译文件位于 `build/typical-problems-methods/main.pdf`。该目标会运行 BibTeX 生成 ElegantBook 所需的辅助文件。依赖见[仓库编译说明](../../docs/build.md)，正文的解析起行控制使用 `needspace`。题解以五份 MinerU Markdown 为底本。各组习题的印刷起始页取自书内目录，已逐题核对的起始印刷页及原 PDF 页序见补录记录。


