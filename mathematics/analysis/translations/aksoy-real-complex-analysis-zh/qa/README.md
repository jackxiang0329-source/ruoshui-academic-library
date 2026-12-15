# Aksoy 译著质检

[返回书目](../README.md) · [录入进度](../progress.md) · [勘误](../ERRATA.md)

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

- 2026-11-30：50份原附属 TeX 已直接归入六个原正文文件，原始内容由 `qa_aksoy_merge_manifest.json` 中的 `inline_hosts` 校验，历史审校读取器仍支持旧路径。单件恢复：`node qa/scripts/qa_aksoy_merged_sources.js --extract 原文件名`。现行编译不需要恢复散文件。

- 2026-11-30：M01—M11 共11份原可执行脚本已无损合入[既有历史档案](scripts/LEGACY_QA.md)，不另建归档。执行 `node qa/scripts/qa_aksoy_merged_sources.js --verify-gates` 核验；`--run-gate 01` 单项，`--run-gate 07 --numeric-only` 保留原参数，`--run-all-gates` 分进程逐项执行。原历史文件名仅为溯源标识。现有编译门禁不变；实际新入口运行尚待验证。
