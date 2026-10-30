# 权威翻译进度（本文件与 Git 历史联合判定）

- 唯一仓库：`jackxiang0329-source/ruoshui-physics-trans`，Private，分支 `main`。
- 书籍：Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics* (Springer 2018)；原 PDF 188 页。
- 六批内容交付总计划：`docs/six-pass-plan.md`。**第 1/6 批进行中，不得标为完成。**
- 已入库原书前言（PDF 页 6–8）、第 1 章开篇及题目 **1.1—1.41（共 41 个原题编号）**，逐题中文题干和译校补解同步提交；对应原印第 1—16 页（PDF 第 11—26 页），第 1.2 节尚未完整录入。
- 文件：`frontmatter/preface.tex`、`chapters/01-hilbert-complete.tex`、`chapters/01-hilbert-fourier.tex`、`solutions/01-hilbert-complete.tex`、`solutions/01-hilbert-fourier.tex`；`main.tex` 统一引用。
- 下一断点：**习题 1.42**（原印第 18 页，PDF 第 28 页）；须先处理原印第 16—17 页（PDF 第 26—27 页）的第 1.2 节导言，然后继续 1.42。
- 待完成：第 1 批剩余原印页 17—32 的内容与答案完整核对；后五批全部其余正文、书末原著答案、文献与回归。
- 数学问题：1.19(e) 原题函数不属于所给空间；1.30(1) 原著简答和按定义计算出的投影不一致，均登记 `errata.md`。
- GitHub Actions：最新已检查的运行 `41044510178` 报告失败，job steps 为空，未有可取得的编译日志；这是**构建未验证**，不能说 PDF 已完成。后续运行须重新核查。
