# Aksoy 译稿质检入口

已迁入的原始质检报告保存在 [QUALITY_PUBLICATION_PASS04_20261026.md](QUALITY_PUBLICATION_PASS04_20261026.md)。本文件仅作统一质检脚本的索引，不表示出版终验通过。

> `.migration-pending` 保持生效。

## 2026-10-28 TeX 结构归并门禁

- 59份历史页码分段已由合并PR归为9份连续正文，逐段原 Git blob 哈希由 `qa_aksoy_merge_manifest.json` 和 `node qa_aksoy_consolidation.js` 校验。
- 原有分段QA仅在测试时复原原始字节；真正的 `\input` 路径仍必须经过新脚本和实际编译验证。
- 本次 XeLaTeX 三轮、PDF 逐页视觉与全部出版检查均待可读成功日志，不属于已通过项。

## M-11：$L^2$ 与 $L^1$ 前提边界

- 源稿现有卷积模块附严格反例：$f_p\in L^2\setminus L^1$，其自卷积在零点有精确值 $2/(2p-1)$。
- 原有 `qa_post8_math_gate11.js` 使用独立空间与频域数值积分核验高斯截断谱能量，而非以同一积分表达式形式自比。
- 这类有限测试不代表全文证明、图像或 XeLaTeX／PDF 出版验收。


### 2026-10-29 Python 源码归并审核边界

十份 `qa_sixpass_05b.py`—`qa_sixpass_05k.py` 已原样归档为 `qa_sixpass_05_followups.py`，保留 SHA/字节数校验和逐轮独立执行入口，减少九份物理 Python 文件。此变更是历史数学回归程序整理，仍需实际执行、独立数学审查与 PDF 版式终验；`.migration-pending` 不撤销。
