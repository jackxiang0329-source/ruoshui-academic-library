# Aksoy 译稿质检入口

已迁入的原始质检报告保存在 [QUALITY_PUBLICATION_PASS04_20261026.md](QUALITY_PUBLICATION_PASS04_20261026.md)。本文件仅作统一质检脚本的索引，不表示出版终验通过。

> `.migration-pending` 保持生效。

## 2026-10-28 TeX 结构归并门禁

- 59份历史页码分段在独立PR拟归为9份连续正文，逐段原 Git blob 哈希由 `qa_aksoy_merge_manifest.json` 和 `node qa_aksoy_consolidation.js` 校验。
- 原有分段QA仅在测试时复原原始字节；真正的 `\input` 路径仍必须经过新脚本和实际编译验证。
- 本次 XeLaTeX 三轮、PDF 逐页视觉与全部出版检查均待可读成功日志，不属于已通过项。
