# 差分方程及其应用

**原著：** Youssef N. Raffoul, *Difference Equations and Applications*, First Edition, Academic Press / Elsevier, 2025。

本项目沿用本仓库 ElegantBook 4.7、A4、XeLaTeX 和差分方程专题译著的工作规范。译文以用户上传的 544 页 PDF 为依据，仅将已逐页核实的内容纳入正文。

## 可复编入口

- `main.tex`：唯一主稿入口；
- `chapters/chapter-01.tex`：第一章已完成的起始段落，原 PDF 物理第 17—22 页（至例 1.2 之前）；
- `terminology.md`、`progress.md`、`quality-check.md`、`figure-audit.md` 与 `errata.md`：翻译、数学审校与图表核验台账。

编译：在本目录执行 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 两至三遍；或使用仓库的 Build changed math books Actions。未看到实际成功的工作流与 PDF 视觉检查结果前，不将本书标记为完整编译通过。

**版权与发布：** 不提交原始 PDF；译稿保留在现有私有仓库中，不代表已有对外公开出版或分发授权。
