# X–ENS 数学口试习题集（五卷法文版中文题解）

原著：Serge Francinou、Hervé Gianella、Serge Nicolas。出版社 Cassini。来源为用户提供的九份 MinerU Markdown，合订文件名所示页段 1–1690。实际扉页为代数三卷、分析两卷；未上传分析第三卷，不凭空补造。

| 卷 | 中文主稿 | 法文对照来源 | 首批题号 |
|---|---|---|---|
| 代数 I | [main.tex](algebra1/main.tex) | [source-fr.md](algebra1/source-fr.md) | 1.1–1.5 |
| 代数 II | [main.tex](algebra2/main.tex) | [source-fr.md](algebra2/source-fr.md) | 1.1–1.5 |
| 代数 III | [main.tex](algebra3/main.tex) | [source-fr.md](algebra3/source-fr.md) | 1.1–1.3 |
| 分析 I | [main.tex](analysis1/main.tex) | [source-fr.md](analysis1/source-fr.md) | 1.1–1.5 |
| 分析 II | [main.tex](analysis2/main.tex) | [source-fr.md](analysis2/source-fr.md) | 1.1–1.5 |

每卷唯一中文主稿及唯一来源文件，不重复归档或增加逐题文件。保留题号与原注明的出题学校。后续中文重构、独立证明、原解对读、图表恢复、编译纠错。仅在合法授权范围内私有学习整理，不公开分发。五卷为部分译审稿，不是完整译本。

## 编译

安装官方 ElegantBook 4.7、XeLaTeX 及中文字体等仓库统一依赖，进入任一卷目录，两次执行 `xelatex -halt-on-error -interaction=nonstopmode main.tex`。当前环境有 XeLaTeX，但 kpsewhich 无法定位 elegantbook.cls，未完成正式编译。见[进度及质检](progress.md)。
