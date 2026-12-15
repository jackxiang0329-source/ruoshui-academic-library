# 《数学分析题解精粹》质检入口

[返回书目](../README.md) · [当前进度](../PROGRESS.md) · [勘误](../ERRATA.md)

- [**52份逐批数学复核报告的完整合订本**](reviews/HISTORY.md)：保留原文、原文件名、题号和稳定锚点；历史单篇从 GitHub 备份分支可复原
- [原页、题号与逐题检查证据合订本](EVIDENCE.json)：保留全部供 `check_source.py` 核查的 CSV 和 JSON
- [源书结构与扫描页号校验器](../check_source.py)
- [符号复算脚本及结果](checks/) · [构建与数学质检记录](quality-check.md)
- [跨两书复算报告](../../../docs/qa/)

当前逐题复核进度沿用原书第799–976题，下一断点为第977题；前批详见 [HISTORY.md](reviews/HISTORY.md) 和书目 [PROGRESS.md](../PROGRESS.md)。合并历史记录不等于新增一轮数学证明或成功 PDF 编译。

来源数据已合并为本目录 `EVIDENCE.json`，保留原文件名、Git Blob SHA-1 与字节数；现行校验器逐条验证。历史单份 CSV/JSON 仍可由 [精简前备份分支](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-deep-simplify-2026-11-22) 恢复。

- [统一数学复算档案](../../../docs/qa/MATH-REVIEW-ARCHIVE.json)：含本书三组历史脚本和输出；使用 `python3 scripts/verify_math_reviews.py --list` 查阅，`--batch 原脚本名` 复算。历史逐批记录中的旧路径可用 `--extract 原完整路径` 恢复。
