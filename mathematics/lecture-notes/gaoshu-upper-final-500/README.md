# 高等数学（上）期末考试精选500题

同济版高等数学上册七章，面向普通本科理工科。共 500 题，填空、选择、判断、计算、证明各 100 道；难度配额为 **压轴 300、较难综合 200**。压轴为编者评级，不是竞赛认证。

**当前处于第二轮终审。** [下载审校 PDF](review/gaoshu-upper-final-500-round2.pdf) · [审校目录](audit/README.md) · [逐题终审台账](audit/final-review.tsv) · [第二轮审校记录](audit/final-review-round2.md) · [正式发布规范](FINAL_REVIEW.md)。审校 PDF 不是定稿。

## 改题与构建

| 要做的事 | 唯一维护入口 |
| --- | --- |
| 改题干、选项和解析 | [填空](01-fill.tex) · [选择](02-choice.tex) · [判断](03-judgment.tex) · [计算](04-calculation.tex) · [证明](05-proof.tex) |
| 改主考点和难度登记 | [topic-register.tsv](topic-register.tsv)；同步逐题台账 |
| 改整书版式 | [main.tex](main.tex) · [cover.tex](cover.tex)；ElegantBook 4.7 由仓库共享，勿另复制 |
| 查数学回归 | [verify_all_math.py](verify_all_math.py)；新增终审批次脚本放在 [audit/checks/](audit/checks/) |
| 查旧记录与脚本 | [历史归档索引](audit/history/README.md) |

`generated/` 的试题、答案和索引由 `assemble.py` 生成，提交时与源码一并更新，勿直接修改。兼容排版 `compat.tex` 只用于诊断。

在本目录执行（需要 Python、SymPy、Node.js、PyMuPDF、Poppler，以及原版 XeLaTeX/中文字体环境）：

```sh
python assemble.py
python verify_topics.py --check
python verify_final_review.py
python build_book.py --math
python verify_pdf.py build/elegantbook/main.pdf
```

`build_book.py --math` 先执行数学回归，再以原版 ElegantBook 编译两遍；PDF、日志和 SHA-256 清单留在 `build/elegantbook/`。GitHub 使用[整书构建工作流](../../../.github/workflows/gaoshu-upper-final-500.yml)，产物仅供审校。正式发布还要求逐题台账通过 `python verify_final_review.py --release`、整书逐页验收并显式发布。
