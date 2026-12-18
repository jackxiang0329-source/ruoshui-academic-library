# 高等数学（上）期末考试精选500题

同济版高等数学上册七章，面向普通本科理工科。共 500 题，填空、选择、判断、计算、证明各 100 道；难度配额为 **压轴 300、较难综合 200**。压轴为编者评级，不是竞赛认证。

**当前处于第二轮终审。** [下载审校 PDF](review/gaoshu-upper-final-500-round2.pdf) · [审校入口、终审规范及证据](audit/README.md)。审校 PDF 不是定稿。

## 改题与构建

| 要做的事 | 唯一维护入口 |
| --- | --- |
| 改题干、选项和解析 | [填空](01-fill.tex) · [选择](02-choice.tex) · [判断](03-judgment.tex) · [计算](04-calculation.tex) · [证明](05-proof.tex) |
| 改主考点、难度或初审依据 | 主考点与难度改题源；初审依据只改 [topic-register.tsv](topic-register.tsv) 的「初审依据」列。涉及终审状态时另更新 [逐题台账](audit/final-review.tsv) |
| 改整书版式 | [主入口 main.tex](main.tex)；[封面](layout/cover.tex)、[四个分册共用导言](layout/standalone.tex)与[诊断版式](layout/compat.tex)集中于 layout/；书名、署名与 PDF 属性共用 [书目信息](layout/book-metadata.tex)；[共享 ElegantBook 4.7](../../../vendor/elegantbook/4.7/README.md) 与 [许可证](../../../vendor/elegantbook/4.7/LICENSE)，无需运行独立安装脚本 |
| 查数学回归 | [verify_all_math.py](verify_all_math.py)是统一运行入口，先只读核对当前五份派生文件，并在临时副本检验管线，再跑数学回归，构建与人工运行均使用这个入口；基础抽检和终审批次脚本统一放在 [audit/checks/](audit/checks/) |
| 查旧记录与脚本 | [历史归档索引](audit/history/README.md) |

`assemble.py` 一次更新 `generated/` 的试题、答案和索引、考点表的派生字段及 [字符相似度筛查表](generated/topic-similarity.tsv)。题号与难度配额只在合稿规则中维护，考点、台账和 PDF 校验共用；考点与字符筛查规则并入 `assemble.py`；旧命令 `python verify_topics.py` 仍可用：默认全量合稿，`--check` 只读检查全部五份派生文件，与主入口行为相同；五份派生文件的清单只在合稿入口维护，构建哈希与回归共用；生成结果与源码一并提交，勿手改派生字段；逐题终审台账不随合稿自动改动。`python build_book.py --compat` 只用于兼容排版诊断，不能代替审校。完整审校须从仓库检出并保留模板符号链接；审校命令会校验模板及许可证，不会下载或改写它们。

在本目录执行（需要 Python、SymPy、Node.js、PyMuPDF、Poppler，以及原版 XeLaTeX/中文字体环境）：

```sh
python assemble.py
python build_book.py --review
```

`build_book.py --review` 核对合稿、台账及数学回归，用原版 ElegantBook 编译两遍，并验收 PDF 内部导航和页数，统一保存本次 PDF、日志、哈希和发布门禁记录到 `build/elegantbook/`。若题源、派生文件或数学脚本清单在构建期间发生变动，本次构建不出具审校凭证。重编同一输出目录会清除上一版证据，普通编译不会沿用旧审校哈希。提交号、输入及 PDF 哈希、内部跳转计数、页数和 PDF 基本信息统一查 `build-result.json`；未绑定 Git 的本地审校以输入哈希为准。[GitHub 整书工作流](../../../.github/workflows/gaoshu-upper-final-500.yml) 的产物同样仅供审校。正式发布还要求逐题台账通过 `python verify_final_review.py --release`、整书逐页验收并显式发布。
