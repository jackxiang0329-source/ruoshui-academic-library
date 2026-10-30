# 物理翻译 · 权威进度与下一续译断点

- 唯一仓库：`jackxiang0329-source/ruoshui-physics-trans`（Private）、分支 `main`。原著 Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics* (Springer, 2018)，用户上传 PDF 共 188 页。
- **第 1/6 批首轮译录已覆盖**原著出版资料、原始目录、前言与第 1 章 §1.1，习题 **1.1—1.41（41 题）** 及同号译校补解；尚未 PDF 视觉验收。
- **第 2/6 批首轮译录已覆盖**第 1 章 §1.2 的全部小节、导言及习题 **1.42—1.132（91 题）**，含全部已确认的子问、公式与 **91 份同号中文译校补解**；原印 pp.16–55（PDF pp.26–65）；该轮已达内容连续性断点，但**存在数学与原印文字待复核项目，不能标为严格质检/出版验收通过**。
- **当前总覆盖：习题 1.1—1.132，共连续 132 道编号题和 132 份同号译校补解**；原著书末 *Answers and Solutions* 原文尚未逐题翻译勾稽，不能把译校补解称作已完整翻译原著解答。
- **下一翻译断点：第 3/6 批，原著第 2 章第 2.1 节习题 2.1**（原印 p.57、PDF p.66）。第 2 章计划包括复变量函数，后续依六批安排推进第 3 章。
- 新增的 LaTeX 文件：`chapters/01-linear-operators-f.tex`（1.91–1.100）、`chapters/01-linear-operators-g.tex`（1.101–1.111）、`chapters/01-linear-operators-h.tex`（1.112–1.132）；解答为 `solutions/01-linear-operators-f.tex` 至 `solutions/01-linear-operators-i.tex`；所有文件已接入 `main.tex`。
- **保留待终核的实质问题**：1.91(2) 未得到原始 $L^2$ 内积下逆范数的最终封闭标量值；1.92 原印算子 $x\partial_x$ 与权重 $x\,dx$ 不相容；1.97(4) 域与无限积分冲突；1.109(2b) 原印两次初值重复；1.131(1a) 提供的指数系并非 $(0,1)$ 上的正交归一系；以及先前勘误。见 `errata.md`、Issue #2。
- **源码质检**：题号连续性、题解配对、`main.tex` 引用、环境计数可由 `scripts/check_coverage.py` 核验；这不是数学终审或 PDF 编译。
- **PDF 状态仍阻塞**：最近已核对的 GitHub Actions 在任何 job step 开始前失败，未取得成功的 ElegantBook XeLaTeX PDF；见 [Issue #1](https://github.com/jackxiang0329-source/ruoshui-physics-trans/issues/1)。不把源码提交当作 PDF 完成。
- 所有交付文件仅推送 GitHub，不生成本地交付版本。继续前先阅读 `AGENTS.md` 与本文件。
