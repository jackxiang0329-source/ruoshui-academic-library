# 高等数学（上）期末考试精选500题

同济版高等数学上册七章，面向普通本科理工科。共 500 题，填空、选择、判断、计算、证明各 100 道；难度配额为 **压轴 300、较难综合 200**。压轴为编者评级，不是竞赛认证。

**当前处于第二轮终审。** [下载审校 PDF](review/gaoshu-upper-final-500-round2.pdf) · [审校入口、终审规范及证据](audit/README.md)。审校 PDF 不是定稿。

## 改题与构建

| 要做的事 | 唯一维护入口 |
| --- | --- |
| 改题干、选项和解析 | [填空](01-fill.tex) · [选择](02-choice.tex) · [判断](03-judgment.tex) · [计算](04-calculation.tex) · [证明](05-proof.tex) |
| 改主考点、难度或初审依据 | 主考点与难度改题源；初审依据只改 [topic-register.tsv](topic-register.tsv) 的「初审依据」列。涉及终审状态时另更新 [逐题台账](audit/final-review.tsv) |
| 改整书版式 | [主入口 main.tex](main.tex)；[封面](layout/cover.tex)、[四个分册共用导言](layout/standalone.tex)与[诊断版式](layout/compat.tex)集中于 layout/；书名、署名与 PDF 属性共用 [书目信息](layout/book-metadata.tex)；[共享 ElegantBook 4.7](../../../vendor/elegantbook/4.7/README.md) 与 [许可证](../../../vendor/elegantbook/4.7/LICENSE)，无需运行独立安装脚本 |
| 查数学回归 | [verify_all_math.py](verify_all_math.py)是统一运行入口，先只读核对当前五份派生文件，并在临时副本检验管线，再跑数学回归；脚本统一位于 [audit/checks/](audit/checks/) |
| 查旧记录与脚本 | [历史归档索引](audit/history/README.md) |

合稿重建 `generated/` 中的试题、答案、索引、筛查表，并同步考点表的派生字段；不手改这些输出。逐题终审状态仍只改台账。旧命令、模板要求和诊断入口统一见[审校说明](audit/README.md#维护命令)。

在本目录执行（需要 Python、SymPy、Node.js、PyMuPDF、Poppler，以及原版 XeLaTeX/中文字体环境）：

```sh
python assemble.py
python build_book.py --review
```

`build_book.py --review` 核对合稿、台账及数学回归，用原版 ElegantBook 编译两遍，并验收 PDF 内部导航和页数；本地输出位于 `build/elegantbook/`。[审校规范](audit/README.md)统一说明输出文件、GitHub 审校包和发布门槛。
