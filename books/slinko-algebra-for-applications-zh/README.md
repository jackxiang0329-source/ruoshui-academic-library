# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

原著：Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020；电子版 ISBN 978-3-030-44074-9；原 PDF 共 376 页。

**第 5/6 轮源码阶段已完成**：卷首、完整第 1—8 章，原著正文至印刷第 **255 页**（PDF 物理第 **266 页**）。本轮新增 21 个逐节 LaTeX 文件、第 7—8 章原有习题及 3 幅可编辑 TikZ 数学图；**这不代表全书已译完**，更不代表全部数学/排版/插图完成出版验收。

**准确下一断点**：第 9 章《附录 A：GAP》的 9.1.1 节，原印第 **257 页** / PDF 第 **267 页**。后续第 9—10 章、集中习题解答、文献、索引等仍需按原著原序继续完成。

## 权威工程资料

- `main.tex`：唯一 XeLaTeX 主入口，按原书连续顺序引入 `chapters/` 源稿。
- `chapters/ch7_1_1.tex` 至 `ch7_3_3.tex`：完整第 7 章，包括纠错与 BCH/RS、数字指纹和相关原书习题。
- `chapters/ch8_1_1.tex` 至 `ch8_3.tex`：完整第 8 章，包括 Kraft 不等式、Huffman、Fitingof、信息熵及相关原书习题。
- `figures/binary_symmetric_channel.tex`、`figures/prefix_code_tree.tex`、`figures/huffman_tree_example8_1_6.tex`：本轮新增的可编辑 TikZ 源图。
- `TERMS.csv`：统一规范简体中文数学术语；`QUALITY_CONTROL.md`：原书源页对应的逐项勘误（本轮新增 M088—M108）。
- `figure-audit.md`、`quality-check.md`：图表逐项核验与 Q1—Q6 独立质量状态；`progress.md`：唯一准确的下一断点和覆盖范围。
- `qa/verify_round5_6.py`：本轮 Golay/BCH/RS、数字指纹、Huffman/Fitingof 等数学样例回归脚本；已加入 `.github/workflows/build-pdf.yml` 的 Slinko 数学检查步骤。前几轮脚本保留。

## 注意

本轮的关键数值已独立验证，但**尚无经确认的 GitHub Actions 全部成功、三轮 XeLaTeX、逐页 PDF 视觉审校及整书独立复编证据**。原书例 7.3.6 的指纹码字表数学结论不成立，译稿忠实保留原印数字并标明反例；不能把有问题的教材数据默默改成自造“正确”数据。

应继续只把权威源码、质检记录和可重建脚本存入 GitHub 私有仓库，不向聊天或 Git 树额外交付原书 PDF、成品 PDF 或 ZIP。


## 最新续译状态（第 6/6 轮）

第 9 章与第 10 章的正文初译现已依序写入主稿，覆盖至原书印刷第 279 页、PDF 第 289 页。下一断点是第 11 章《习题解答》（PDF 第 290 页）。图 10.1 尚未忠实重绘，习题解答、参考文献与索引仍未完成。PDF 编译、数学终审和逐页视觉检查尚未验收。此节优先于上方历史进度表述。
