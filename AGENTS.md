# 物理翻译仓库长期执行规范

本仓库沿用 `ruoshui_math_tran/AGENTS.md` 及 `docs/math-book-quality-standard.md` 的严格标准；用户当前指令优先。

- 源书：Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics*, Springer 2018，PDF 共 188 页，原印页 1–181（含答案和书目），私有译稿。每次先核对源书可读性与进度，不推断缺失页。
- **六批内容交付不等同六类质检**。六批覆盖前言、全部四章、原书答案、书目及非编号材料；一批完结必须有覆盖台账证据。
- 译文必须完整忠实；严格保留原书 (1.1)… 等编号、全部子问、答案、公式、特殊符号及原页来源。明确区分原书简答和译校独立补解；有疑点先登记，不隐瞒。
- 术语简体中文统一，公式符号逐项复核；绘图采用 TikZ，逐项与原图比对；排版**官方 ElegantBook 4.7、A4、XeLaTeX**，封面原创，必须通过真实 Actions 编译。
- 提交到私有仓库 `main` 的权威路径；不提交源书 PDF、大型本地 ZIP、生成 PDF 或私人文件。PDF 使用 GitHub Actions Artifact，在工作流成功且视觉检查前不能称验收通过。
- 每次修改 `progress.md`、`quality-check.md`，记录 Git SHA/真实断点/检查范围。下一次从最后已核实题号衔接；不要写空白占位内容到读者正文。
- 不承诺后台自行继续；用户发“继续”时执行下一个可核验批次。
