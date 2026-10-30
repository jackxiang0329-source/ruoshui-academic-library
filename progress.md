# 物理翻译 · 权威进度（2026-10-30）

- 唯一仓库：jackxiang0329-source/ruoshui-physics-trans，主分支 main；原著 Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics* (Springer, 2018)，原始 PDF 188 页。
- **第 1/6 批**：第 1 章 1.1—1.41（41 题），初录题干与独立译校补解。
- **第 2/6 批**：第 1 章 1.42—1.132（91 题），初录题干与独立译校补解。
- **第 3/6 批**：第 2 章 2.1—2.48（48 题）、第 3 章 3.1—3.42（42 题），计划页段的编号题已初录；非编号内容、图形、原书附录及 PDF 验收尚未完成。
- **第 4/6 批正在进行**：第 3 章 3.43—3.70（28 题）初录完成，其中本轮 **3.58—3.70 新增 13 道题及同号解析**，原印 pp.98—103、PDF pp.106—111。
- **累计首轮 250 道原书编号题、250 份对应独立译校补解**（第 1 章 132、第 2 章 48、第 3 章 70）；独立补解不等于作者书末原答案逐字译录。
- **下一断点：3.71，原印 p.103 / PDF p.111。** 继续一阶 ODE、格林函数及后续拉普拉斯变换。
- 本轮新增章节文件：chapters/03-distributions-h.tex、chapters/03-operators-cont.tex、chapters/03-ode-greens-a.tex；对应解答文件：solutions/03-distributions-h.tex、03-operators-cont-a.tex、03-operators-cont-b.tex、03-ode-greens-a.tex，均已通过 main.tex 引用。
- 题号检测 scripts/check_coverage.py 现在以第 3 章 3.1—3.70 的 70 道题与 70 份解答为目标。
- 来源校勘：3.62(1) 原印 Dirac 梳恒等式疑似差系数 2；3.63(2) 柯西核总质量为 π，趋近 πδ，需除以 π 才是标准 δ 核。详见 errata.md。
- 未完成的质量门槛：早期数学争议的独立终审、原书书末作者答案逐条对照、原始图表/TikZ、实际 ElegantBook 4.7 A4 XeLaTeX 构建和 PDF 视觉检查。GitHub Actions 之前的 runner 阻塞见 Issue #1。不能将源码入库等同出版验收。
- 只在 GitHub 推送文件，不生成本地交付版本。下轮先阅读 AGENTS.md、progress.md、quality-check.md。
