# 物理翻译｜权威进度及续译断点（2026-10-30）

- 私有仓库：`jackxiang0329-source/ruoshui-physics-trans`；主分支 `main`。原著：Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics*，Springer 2018，用户 PDF 188 页。
- **第 1/6 批**：第 1 章 §1.1，习题 1.1—1.41 共 41 道及逐题独立译校补解，首轮 TeX 已入库。
- **第 2/6 批**：第 1 章 §1.2，习题 1.42—1.132 共 91 道及逐题独立译校补解，首轮 TeX 已入库。
- **第 3/6 批进行中**：第 2 章 §2.1—§2.3 的 **2.1—2.48 共 48 道**全部编号题及同号补解已首轮录入；第 3 章引言、§3.1 约定及 **3.1—3.7 共 7 道**也已录入并接入主 TeX。
- **累计：187 道原题编号与 187 份同号独立译校解答**（132 + 48 + 7）；仅代表初录覆盖，不等于严格数学终审或原著答案完整译录。
- **下一个断点：3.8**，原印第 77 页、PDF 第 85 页，继续傅里叶变换与格林函数。第 3/6 批规划继续到第三章前半部分。
- 新增文件：`chapters/02-complex-integrals-c.tex`、`chapters/02-complex-conformal.tex`、`chapters/03-fourier-basics-a.tex`，以及对应 `solutions/*.tex`；均已加入 `main.tex`。题号完整性由 `scripts/check_coverage.py` 静态检查。
- 本轮数学复核关切：2.34 的复对数/根式分支归一化与跳跃符号；2.47、2.48 双圆相切点对应无穷远的边界奇性；3.6 中特征指数平面与复频平面的共轭问题。之前的第一章 1.91、1.92、1.97、1.109、1.131 等问题仍在 `errata.md`。
- 图 2.1—2.8 以及第 3 章要求作图的频谱和格林函数仍需完整重绘和视觉核对。原书书末 `Answers and Solutions` 也仍须第 5、6 批逐条忠实译录与核对。
- 采用官方 ElegantBook 类文件和 A4 设置；**尚无成功 XeLaTeX 生成 PDF 的验证**。之前 GitHub Actions 在任何 steps 前失败，见 Issue #1。
- 用户要求所有文件仅推送 GitHub，不生成本地交付文件。
