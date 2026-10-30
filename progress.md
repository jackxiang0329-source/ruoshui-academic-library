# 物理翻译 · 权威进度与续译断点

- 私有仓库：`jackxiang0329-source/ruoshui-physics-trans`；权威分支：`main`；原书：Cicogna (Springer, 2018)，用户上传 PDF 188 页。
- **第 1/6 批**：原书出版资料、前言、第 1 章 §1.1，习题 **1.1—1.41** 与 41 份译校补解已在 TeX 源稿中录入。未完成官方 PDF 验收。
- **第 2/6 批：进行中**。已录入 §1.2 导言以及习题 **1.42—1.90** 共 **49 道完整题号**，含全部小问；另有 **49 份逐题译校补解**。范围为原印 pp.16–37（PDF pp.26–47）。
- 截至当前的累计 TeX 题号覆盖：**1.1—1.90，连续 90 道原题、90 份对应译校补解**。这些是译校展开的解答，原书书末作者简答/原解仍须在第 5、6 批逐段翻译及勾稽。
- 第 2/6 批下一断点：**习题 1.91**，原印 p.38（PDF p.48），继续 §1.2.4 微分算子部分。第 2 批预计延续到原印 p.56 的第 1 章末。
- 当前源码结构：`main.tex` 串接 `chapters/01-hilbert-*.tex`、`chapters/01-linear-operators-a.tex`（1.42—1.61）、`chapters/01-linear-operators-b.tex`（1.62—1.73）、`chapters/01-linear-operators-c.tex`（1.74—1.82）、`chapters/01-linear-operators-d.tex`（1.83—1.90），以及对应七份 `solutions/*.tex` 文件。
- 校勘 Issue：[#2](https://github.com/jackxiang0329-source/ruoshui-physics-trans/issues/2)；已知严肃校勘：1.53(3) 对任意复系数的范数简式、1.55(3) 像的极限、1.59(4) 幂序列奇偶性、1.63(4) 稠密核下零算子例外；另有前批 1.19(e)、1.30(1)；见 `errata.md`。
- **静态验证**：核对所有 90 份题号和解答编号、一一对应，并检查 TeX 源码引用及基本环境计数；这是静态检查，并不等同数学严格复核或 PDF 视觉验收。
- **GitHub Actions 构建阻塞**：仓库 Actions 之前多次作业在执行任何 steps 前即失败；最新核验 [run 41048176653](https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41048176653) 在 2 秒内失败且 job steps 为空（对应主分支提交 dddef6a9）；已登记 [Issue #1](https://github.com/jackxiang0329-source/ruoshui-physics-trans/issues/1)。未取得成功 PDF，不得宣称 XeLaTeX 或 A4 终验收通过。
- 继续工作：读取本文件、`quality-check.md`、`errata.md`，从 1.91 继续（不要重录前 90 题）。
