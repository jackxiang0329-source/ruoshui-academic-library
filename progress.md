# 物理翻译｜权威进度（2026-10-30）

- 仅使用私有仓库 `jackxiang0329-source/ruoshui-physics-trans` 的 `main` 分支存放交付源码。原著 Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics* (Springer, 2018)，原 PDF 188 页。
- **第 1/6 批**：第 1 章 1.1—1.41，共 41 题与 41 份独立译校解答首轮录入。
- **第 2/6 批**：第 1 章 1.42—1.132，共 91 题与 91 份独立译校解答首轮录入。
- **第 3/6 批的编号题首轮覆盖**：第 2 章 2.1—2.48（48 题），第 3 章 3.1—3.42（42 题）；尚未完成该批所涉图形、非编号内容与正式验收。
- **第 4/6 批进行中**：第 3 章 3.43—3.89 已首轮录入。本轮新增 **3.71—3.89（19 题及 19 份同号独立译校解答）**。原印 pp.103—109 / PDF pp.111—117。
- **累计首轮：269 道原书编号题与 269 份同号独立译校解答**（132 + 48 + 89）；不能把这些独立推导算作书末作者答案的逐字翻译。
- **下一题：3.90（原印 p.110 / PDF p.118）**，第 3 章 §3.2.4 “一般线性系统及其格林函数”。
- 本轮新增题干文件：`chapters/03-ode-greens-b.tex`、`03-ode-greens-c.tex`、`03-ode-greens-d.tex`、`03-spatial-boundary-a.tex`；对应 `solutions/03-ode-greens-b1.tex`、`b2.tex`、`c.tex`、`d1.tex`、`d2.tex`、`03-spatial-boundary-a.tex`。全部已接入 `main.tex`，检查脚本目标延长至第三章 3.89。
- **本轮已远端回读检查**：19 个题号与 19 个解答连续一一对应，全部 10 个新增文件均被主稿引用，环境及数学定界符静态计数正常。对应整合提交 `27192e1883015aa7a37b07c7a8ef2ab10bf0c5e0`（仅表明接入和脚本目标，非成功编译）。
- **重点校勘**：3.71(1a) 与 3.85 的不等号在 PDF 文本抽取中易丢失；3.73(3b) 对一般 $h\in L^2$ 并无所声称的 $L^2$ 极限，需补充 $\cos\omega\widehat h(\omega)/\omega\in L^2$ 或接受反例；3.89 在 $u(0)=u(\pi)=0$ 时存在可解性障碍。详情见 `errata.md` 与 `quality-check.md`。
- 仍未完成：全书原书附录答案逐条勾稽、数学第二人终审、原始插图 TikZ/视觉对照、ElegantBook 4.7 的 A4 XeLaTeX 成功构建与 PDF 逐页验收；GitHub Actions 历史阻塞见 Issue #1。
- 用户要求直接推送 GitHub，不生成本地交付文件。下一轮先读取 `AGENTS.md`、本文件和 `quality-check.md`。
