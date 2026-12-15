# 黎曼 ζ 函数与 Alpöge–Claude 证明解读｜QC17 中文数学译注

## 新增：广义黎曼猜想约 500 页严格证明重构（第四至二十批）

- [第四批中文 XeLaTeX 源码与独立入口](grh-500p/README.md)（第 19--86 章）
- [论文依赖与未闭合事项](grh-500p/STATUS.md)
- [固定 Lean 源码追踪与第十四批已证明子结果](grh-500p/LEAN-SOURCE-AUDIT-02.md)
- [第十五批 Lean 局部零点与 DHHyper 的严格审计](grh-500p/LEAN-SOURCE-AUDIT-03.md)
- [第十六批 DHPrime、Jensen 重数界与外部 Lean 核验审计](grh-500p/LEAN-SOURCE-AUDIT-04.md)
- [第十七批 LandauLocal3、DHLocal、DHIneqF 数学闭合审计](grh-500p/LEAN-SOURCE-AUDIT-05.md)
- [第十八批 Deuring–Heilbronn B=3 终端量化审计](grh-500p/LEAN-SOURCE-AUDIT-06.md)
- [第十九批 ExcBound、ZFRDirichlet 与 ZeroSum 完整分层数学审计](grh-500p/LEAN-SOURCE-AUDIT-07.md)
- [第二十批 PNT 近远范围、Abel、SharpenS 与相对素数计数审计](grh-500p/LEAN-SOURCE-AUDIT-08.md)
- [历史云端 XeLaTeX 编译配置（待恢复）](../../../../docs/migration-audit/workflows/mathematics/lecture-notes/grh-500p.yml)

该工程与以下 QC17 译注、compact 100 页历史稿分开保存；尚未把之前对话的 74 页准确源码合订入库。第四至二十批包含严格条件式推导，不等于独立证明已闭合。


该目录收录 **QC17 统一排版阅读版**的可编辑 XeLaTeX/TikZ 源码，与完整数学认证不同。

## 编译

在仓库内进入本项目目录后执行：

```bash
bash scripts/build.sh
```

依赖：TeX Live（含 `xelatex`、`ctexbook`、TikZ、amsmath、fontspec 等）、Noto Serif/Sans CJK SC、DejaVu 字体、Python 3 及 `PyMuPDF`（`pip install pymupdf`）。输出位于 `build/Alpoge_Claude_中文译注_QC17_合订阅读版.pdf`。原 QC17 制作环境所得阅读版共 **178 页**，不同字体和 TeX Live 版本可能造成分页变化。

## 文件结构

- `tex/Frontmatter_Designed.tex`：全书封面、说明、目录、术语表（TikZ 矢量绘图）。
- `tex/parts/Part_01_Editorial.tex` 至 `Part_10_Editorial.tex`：十辑中文数学译注，各自可独立 XeLaTeX 编译。
- `tex/Alpoge_Claude_QC17_编校终检与数学公式保留审计.tex`：质检报告的 LaTeX 源文件。
- `scripts/build.sh`：跨目录的便携式增量编译脚本，支持重新运行时跳过未变动的分辑。
- `scripts/merge.py`：合订 PDF、恢复75个书签并添加统一页码。
- `scripts/legacy/`：QC17 既有制作与审计脚本，原始脚本仍含历史工作目录的绝对路径，作为审计来源保留，**不要把它们当作便携式一键编译入口**。
- `meta/`：结构和公式保留统计数据。

## 学术范围

这是基于 164 页英文原稿的中文结构化译注，**不是无删节逐句翻译**。此前的公式勘误已保留在各辑排版源码中，历史 QC1–QC16 审计文件未混入正文。本项目不代表对主不等式 (M)、Lean 依赖闭包或黎曼猜想的独立认证。请以原始论文及正式可靠证明为准。

## 编校要求

保持术语一致、避免草稿式语言、确保深色提示框文字清晰，数学公式统一使用 LaTeX；后续编辑请先修改 `tex/` 下原始文件，再运行 `bash scripts/build.sh` 重编译核验。
