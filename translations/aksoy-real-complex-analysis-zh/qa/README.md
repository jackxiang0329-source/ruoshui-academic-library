# Aksoy 译著质检

[返回书目](../README.md) · [录入进度](../PROGRESS.md) · [勘误](../ERRATA.md)

- [完整历史报告](reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md) · [出版规范档案](reports/PUBLICATION_STANDARDS_ARCHIVE.md)
- [六轮质检总控](reports/QUALITY_AUDIT_SIXPASS.md) · [八轮质检总控](reports/QA_EIGHT_ROUNDS_CONTROL.md) · [逐页台账](reports/QA_EIGHT_PAGE_LEDGER.md)

- [历史24份阶段质检脚本的完整源码合订本](scripts/LEGACY_QA.md)：每份保留原Git Blob SHA、代码全文与恢复路径；当前可执行总控及出版门禁保持独立
- [插图质检](reports/FIGURE_QA.md) · [构建验收](reports/QUALITY_POST8_BUILD_GATE12.md) · [质检脚本与清单](scripts/)

从书目目录执行源码与历史档案核验。

```sh
node qa/scripts/qa_aksoy_consolidation.js
node qa/scripts/qa_post8_build_gate12.js
python3 qa/scripts/qa_verify_audit_archives.py
```
