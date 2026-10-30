# 物理翻译 · 权威续译进度（2026-10-30）

- **唯一仓库**：`jackxiang0329-source/ruoshui-physics-trans`，只使用 `main` 存放交付源码。原著 Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics*, Springer 2018，PDF 188 页。
- **第 1/6 批**：第 1 章 1.1—1.41（41 题与同号独立译校补解），编号首轮已录。
- **第 2/6 批**：第 1 章 1.42—1.132（91 题与同号独立译校补解），编号首轮已录。
- **第 3/6 批**：第 2 章 2.1—2.48（48 题），第 3 章 3.1—3.42（42 题），编号首轮已录；非编号原文、图形、原著附录及 PDF 尚待正式验收。
- **第 4/6 批**：第 3 章 3.43—3.131 已完成编号题与同号独立补解的首轮录入。本轮一次推进 **3.90—3.131 共 42 道编号题及 42 份独立解析**，覆盖原印 pp.110—126 / PDF pp.118—133；第三章连续编号 **3.1—3.131（131 题）**。第三章原书正文还有非编号说明/图示与最终答案对照，不能把编号齐全等同整批交付验收。
- **第 5/6 批已启动**：第 4 章群与群表示 4.1—4.12 共 12 道题和 12 份独立译校解答首轮入库，原印 pp.127—130 / PDF pp.134—137。
- **累计编号题首轮覆盖：323 道题、323 份同号独立译校补解**（第 1 章 132 + 第 2 章 48 + 第 3 章 131 + 第 4 章 12）。
- **下一断点：第 4 章 4.13，原印 p.130、PDF p.137**，进入李群与李代数题组；仍属第 5/6 批。此前先读 `AGENTS.md`、本文件及 `quality-check.md` 避免重复。
- 第 4 章新增：`chapters/04-groups-basic-a.tex`、`chapters/04-groups-basic-b.tex` 及对应 `solutions/` 两个文件，均已接入 `main.tex`，静态覆盖脚本新增第 4 章 4.1—4.12 连续检查。
- 本轮新增题干文件：`chapters/03-linear-systems-a.tex`、`03-linear-systems-b.tex`、`03-pde-heat-a.tex`、`03-pde-wave-a.tex`、`03-pde-laplace-a.tex`、`03-laplace-a.tex`、`03-laplace-b.tex`、`03-laplace-c.tex`；新增解析文件为相应 `solutions/` 八类中的九份（含 `03-linear-systems-c.tex`）。
- 所有 **17 个新增文件**已接入 `main.tex`；`scripts/check_coverage.py` 目标为第三章 131 道题与 131 份解答。GitHub 远端回读本轮所有文件，确认 3.90—3.131 题目和解答各 42 个、严格连续、无漏引用、基本 LaTeX 环境及美元数学定界符数量配对。
- **特别校勘**：3.108(1) 有真正两侧共振 $v=\pm c$；3.112 的“缓增推出频域支撑只有零点”需补充 $y\to\infty$ 的整体增长条件；3.120 的 $\theta(x)e^{+\sqrt x}$ Laplace 横坐标虽为 0，但并非缓增分布；3.123 原题表达的阻抗 Green 核与电流响应核需分开。详见 `errata.md`、`quality-check.md`。
- **未验收项**：原著书末 Answers and Solutions 逐句译录和对照、所有原图 TikZ 和视觉核验、独立第二人数学终审、ElegantBook 4.7 / A4 / XeLaTeX 成功运行以及 PDF 逐页溢出/字体核验。历史 GitHub Actions 阻塞见 Issue #1。
- 用户要求所有文件只推送 GitHub，不生成本地交付文件。

- **本轮合计新增 54 道题/54 份独立解析**：第 3 章 3.90—3.131（42 对）与第 4 章 4.1—4.12（12 对）。已分别远端回读，全部新增题号连续且同号解析对应，全部 21 个新 TeX 文件均通过 `main.tex` 引用（第 3 章 17 个、第 4 章 4 个）。基本环境与数学定界符检查正常。第 4 章 4.12 原印快度写 `arctan(v/c)`，正确双曲快度为 `artanh(v/c)`，详见勘误。
