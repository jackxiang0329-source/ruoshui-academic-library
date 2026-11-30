# Aksoy 译稿质检入口

已迁入的原始质检报告保存在 [QUALITY_PUBLICATION_PASS04_20261026.md](QUALITY_PUBLICATION_PASS04_20261026.md)。本文件仅作统一质检脚本的索引，不表示出版终验通过。

> `.migration-pending` 保持生效。

## 2026-10-28 TeX 结构归并门禁

- 59份历史页码分段已由合并PR归为9份连续正文，逐段原 Git blob 哈希由 `qa/scripts/qa_aksoy_merge_manifest.json` 和 `node qa/scripts/qa_aksoy_consolidation.js` 校验。
- 原有分段QA仅在测试时复原原始字节；真正的 `\input` 路径仍必须经过新脚本和实际编译验证。
- 本次 XeLaTeX 三轮、PDF 逐页视觉与全部出版检查均待可读成功日志，不属于已通过项。

## M-11：$L^2$ 与 $L^1$ 前提边界

- 源稿现有卷积模块附严格反例：$f_p\in L^2\setminus L^1$，其自卷积在零点有精确值 $2/(2p-1)$。
- 原有 `qa/scripts/qa_post8_math_gate11.js` 使用独立空间与频域数值积分核验高斯截断谱能量，而非以同一积分表达式形式自比。
- 这类有限测试不代表全文证明、图像或 XeLaTeX／PDF 出版验收。


### 2026-10-29 Python 源码归并审核边界

十份 `qa_sixpass_05b.py`—`qa_sixpass_05k.py` 已原样归档为 `qa/scripts/qa_sixpass_05_followups.py`，保留 SHA/字节数校验和逐轮独立执行入口，减少九份物理 Python 文件。此变更是历史数学回归程序整理，仍需实际执行、独立数学审查与 PDF 版式终验；`.migration-pending` 不撤销。


## 2026-10-29 第六轮精确/数值数学脚本归档

原 `qa_sixpass_06a.py`、`qa_sixpass_06b.py`、`qa_sixpass_06c.py` 三个独立回归程序已逐字打包为 `qa/scripts/qa_sixpass_06_archive.py` 并留存每段原 Git SHA、UTF-8长度，减少两份物理文件；原数学断言逐字保留并可在独立Python子进程运行。本轮只完成归档完整性静态校验，未取得远端Actions和完整数学回归、XeLaTeX/PDF终验成功日志；不撤销迁移中标记。


## 2026-10-29 前五轮数学脚本归档与新的 CI 调用入口

原 `qa_sixpass_01.py`—`qa_sixpass_05.py` 五份Python数学回归已无损合为 `qa/scripts/qa_sixpass_01_05_archive.py`，每份保留全部源码、原 Git Blob SHA-1 和 UTF-8长度、原执行顺序和独立Python子进程入口。相应 Actions 现在设置数学依赖并运行前五轮，以及原先已有的第五轮后续/第六轮归档；这个CI配置变更不是成功执行证据。未取得实际 SymPy/mpmath 数学回归、XeLaTeX/PDF逐页核验前，保持完整数学与出版终审阻塞。

## 2026-11-30 深度合订

50份附属源码共220,055字节，逐项回读提取后重新计算 Git blob SHA 全部一致；六份原正文也可逐字节反向恢复，SHA 6/6一致。现有59份历史正文切片的清单保持，扩展同一个校验入口与原模块读取器。未重新执行数学复算及 XeLaTeX/PDF 视觉验收。

2026-11-30：11份阶段数学脚本共45,263字节，合订后逐项提取并重新计算 Git blob SHA 全部一致。现有读取器增加统一运行入口；未实际运行新入口或重跑数学检查。
