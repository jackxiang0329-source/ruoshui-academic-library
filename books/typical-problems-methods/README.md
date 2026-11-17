# 数学分析中的典型问题与方法

据裴礼文著《数学分析中的典型问题与方法》第 3 版（高等教育出版社，2021 年）整理。题面沿用原书编号，各小问保留在原大题内，题面后紧接完整解析。版式采用仓库的 ElegantBook 4.7、讲义的青色题框、解析样式及共用封面。

- [LaTeX 主文件](main.tex) · [第 1 章](ch01.tex) · [第 2 章](ch02.tex) · [第 3 章](ch03.tex) · [第 4 章](ch04.tex) · [第 5 章](ch05.tex) · [第 6 章](ch06.tex) · [第 7 章](ch07.tex) · [题解 PDF](solutions.pdf)
- [录入进度与 OCR 定位](PROGRESS.md) · [题面与解析勘误](ERRATA.md)

全书 7 章的单元练习均已录入，共 694 道编号题及 261 道正文练习、思考、类题、应用题与例题补证，均附解析。

在仓库根目录运行以下命令。

```sh
make typical-problems-methods
```

编译文件位于 `build/typical-problems-methods/main.pdf`。该目标会运行 BibTeX 生成 ElegantBook 所需的辅助文件。依赖见[仓库编译说明](../../docs/build.md)，正文的解析起行控制使用 `needspace`。题解以五份 MinerU Markdown 为底本。各组习题的印刷起始页取自书内目录，逐题印刷页和原 PDF 页序待原 PDF 核对。
