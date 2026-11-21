# 线性代数习题集：中高难度1000例

质检修订版，20 章，每章 50 题。**原版采用 200 个题族的参数变式，加 200 道补充题；现已开始将低价值变式逐号替换为不同证明方法的独立题。当前第 511--540 题及第 12--20 章的 54 题合计 84 道已经原位改为不同证明机制的专题题，并附完整证明。** 保留原 A4 封面、交互目录和章节题框。公众号署名移至前言的版本说明。

- [习题册 PDF（旧版，未包含 2026-11-21 的重构题）](线性代数习题集：中高难度1000例.pdf)
- [提示与要点 PDF（旧版）](线性代数习题集：提示与要点.pdf) · 最新独立证明请阅读下方 TeX 源码
- [题族与参数表](docs/families.csv) · 参数含义、题号与追加的变式
- [题号索引](docs/exercises.csv) · 题型、难度、前置知识、参考用时及提示条目
- [审读记录与专题参考](docs/review.md)
- [第 511--515 题的独立严格证明](guide/independent-proofs-511-515.tex)
- [第 516--520 题的独立严格证明](guide/independent-proofs-516-520.tex)
- [第 12--20 章跨章节第一组证明](guide/independent-proofs-cross-chapters-a.tex)
- [第 12--20 章跨章节第二组证明](guide/independent-proofs-cross-chapters-b.tex)
- [第 12--20 章跨章节第三组证明](guide/independent-proofs-cross-chapters-c.tex)
- [第 12--20 章跨章节第四组证明](guide/independent-proofs-cross-chapters-d.tex)
- [第 12--20 章跨章节第五组证明](guide/independent-proofs-cross-chapters-e.tex)
- [第 12--20 章跨章节第六组证明](guide/independent-proofs-cross-chapters-f.tex)
- [独立证明重构与阶段性重复审计清单](docs/REBUILD-AUDIT-2026-11-21.md)

## 2027 统考考纲纠偏最新状态

**84 道独立重构**中，第 **521–535** 题已按 2027 考研数学一、二、三线代共同考点重写，配有独立 LaTeX 证明。原有 64 道独立重构题尚未全部通过考纲复核，不能直接当作统考题。另有原题族 **716 道**（其中 **516 道**同机制参数变式）、补充题 **200 道**，总题号仍是 1000。完整分层规则见 [2027统考考纲重构登记](docs/2027-KAOYAN-EXAM-SCOPE.md)。

**提醒：** 现存 PDF 是历史构建产物；本次仅同步 TeX 源码、题目元数据和题族索引，GitHub Actions 与 XeLaTeX/PDF 仍须通过实际验收，不能把 84 道视作 84 道已经数学终审合格的考研题。

## 编译与校验

编译需 XeLaTeX、latexmk、xeCJK、Unicode Math、Latin Modern Math、TikZ、tcolorbox、AMS-LaTeX、mathtools、fancyhdr、titlesec 和 multicol。中文优先使用 Noto CJK，缺少时使用 TeX Live 自带的 Fandol。可用带上述宏包和字体的 TeX Live、MacTeX 或 MiKTeX。

~~~sh
make               # 编译两册
make pdf           # 仅编译习题册
make hints         # 仅编译提示册
make source-qa     # 只验证题号、独立证明覆盖、原题族和 CSV 元信息；不需要 TeX 环境
make check         # 先运行 source-qa，再编译并检查两册，需要 Python 3、Poppler 和 PyMuPDF
~~~

生成文件为 build/main.pdf 与 build/hints.pdf。也可在仓库根目录分别对 main.tex、hints.tex 运行 latexmk -xelatex -outdir=build。

## 源码结构

chapters/01.tex 至 chapters/20.tex 是逐章题面。guide/chapters/01.tex 至 guide/chapters/20.tex 是原题族提示及标签；已替换的 84 道题另有独立证明附录。两册通过统一索引关联题号和原题族提示；独立重构题的题型、难度、题源信息另行登记。preamble.tex 与 bookstyle.tex 保存字体和版式。contents.tex 保存目录的专题分组，页码和跳转由 LaTeX 引用解析。每题的难度及参考用时为编排估计。

## 防重复静态检查

[检查脚本](tools/check_independent_proofs.py) 对 20 章的 1000 个题号、84 道已独立重构题的证明正文、原题族剩余 721 个题号、200 道补充题及索引进行结构核对。可执行 `make source-qa`。该脚本只进行语法与文本结构检查，**不证明题目数学意义独立、证明逻辑正确或 PDF 排版合格**。已新增 GitHub Actions 工作流 `.github/workflows/proof-source-qa.yml`。首个运行产生了失败结论，因日志暂时不可读取，**不能将其记为通过**；源码检查逻辑与仓库其他结构修改需在 Actions 恢复后继续验收。

## 独立证明最新进度（2026-11-21）

第 12–20 章前两个题族各已替换两道仅改变矩阵阶数的练习，对应题号为每章第 11、12、21、22、31、32 题；第 11 章另有 30 题。故当前为 **84 道独立重构题**、**716 道尚留在原 200 题族的题**及 **200 道补充题**。其中原题族内按编排识别的同机制参数变式还有 **516 道**，仍待继续筛查替换。原 PDF 是旧版，尚未按当前源码重编译或审稿。

## 2026-11-21 新增独立证明（第三轮）

原位重构第 `581–582`、`631–632`、`681–682`、`731–732`、`781–782`、`831–832`、`881–882`、`931–932`、`981–982` 题，共 18 道。新增证法涵盖 Minkowski 行列式、Moore–Penrose 秩稳定、核范数软阈值、酉扩张、Hodge 星算子、外幂 Jordan 型、Davis–Kahan 型残差角估计、电阻度量、Kirchhoff 指数、辛 Cayley 变换、量子协方差、有限域 Gauss 和、Riesz 谱投影及最优能量控制。题面、独立证明、旧题族映射、难度标签和 QA 编码均已同步入库。此状态不代表数学独立终审或 XeLaTeX、PDF 已通过。

当前归一化重复概况：503 种不同归一题面、497 个冗余位置，旧题族还需复核 521 个升阶参数变式。以上为字面结构统计，不代表 1000 道数学命题彼此独立或已通过数学终审。
