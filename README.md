# 线性代数习题集：中高难度1000例

> **2026-11-21 最新 GitHub 主分支进度**：20 章共 1000 个连续题号，**134 道具有独立 LaTeX 证明**（其中 70 道已按 2027 统考数学一／二／三的基础知识方法重写，64 道历史独立证明尚待考纲逐题复核）；**666 道旧题族题**（其中约 466 道同证明机制参数变式）及 **200 道补充题**尚需继续清理、逐题检验或重构。不能把“1000 个题号”当作“1000 道考纲内、不同机制且数学终审通过的证明题”。

本项目正把仅变更数字、矩阵阶数以及原有张量、外幂、数值矩阵等超纲题逐号替换为原创综合证明。题面保留原编号，解析、CSV、题族、提示目录与 [2027 考纲登记](docs/2027-KAOYAN-EXAM-SCOPE.md) 同步更新。卷种归类是依据公开摘要的**暂定标签**，正式认定仍须逐条核对 2027 官方纸本大纲。

**最新重构证明入口（均为已推送的 TeX 源码）：**
[521–540](guide/independent-proofs-521-525.tex)（分段见提示源文件）；
[553–560、563–564](guide/independent-proofs-553-564.tex)；
[603–610、613–614](guide/independent-proofs-603-614.tex)；
[653–660、663–664](guide/independent-proofs-653-664.tex)；
[703–710、713–714](guide/independent-proofs-703-714.tex)；
[753–760、763–764](guide/independent-proofs-753-764.tex)。

**验收边界：** 源码题号、独立证明编号和题族索引已作静态比对；跨全部仓库的数学命题同构去重、独立数学终审、XeLaTeX 实编译和新版 PDF 逐页核验均未完成。GitHub Actions 曾持续报告失败；不可宣称 CI 或 PDF 已通过。现有 PDF 是旧版，不能反映上述新题。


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

目前 **134 道**存在独立证明附录；其中 **70 道**最近按统考数一、数二、数三共有线代知识进行实质重构。另 64 道历史独立题可能包含超纲数学专业理论，尚需逐题清退或重写。其余 **666 道原题族题**与 **200 道补充题**不因题号存在而自动认定符合考纲。新题按行列式、矩阵运算与秩、向量组、线性方程组、特征值与对角化、二次型与正定性等方式分类。

[2027 年考纲登记及来源说明](docs/2027-KAOYAN-EXAM-SCOPE.md) 是统计与复核的入口；[跨批次去重审计记录](docs/REBUILD-AUDIT-2026-11-21.md) 保留各轮历史快照。原 PDF 尚未按最新 TeX 重新编译。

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

## 防重复静态检查与最新统计

[源码校验脚本](tools/check_independent_proofs.py) 登记并检查 20 章 1000 个连续题号、**134 道独立解析**、**666 道旧题族题**及 200 道补充题，要求每份解析都被提示册引用。已从 GitHub 读取第 11–20 章的 500 道题面检查字面数字归一化冲突；这只能排除明显的字面重复，不能证明跨章节或跨仓库的数学命题真正不同。可通过 \`make source-qa\` 运行完整静态校验。

**2026-11-21 当前数值以本节与文件顶部为准。** 此处之后保留的早期 64/74/79/84/94 道及相应重复统计均是历史工作记录，不代表当前主分支。GitHub Actions 的运行失败仍未完成根因诊断，不能据此宣称自动化质检通过。

## 历史增录记录（下文均为当时快照）

## 2026-11-21 新增独立证明（第三轮）

原位重构第 `581–582`、`631–632`、`681–682`、`731–732`、`781–782`、`831–832`、`881–882`、`931–932`、`981–982` 题，共 18 道。新增证法涵盖 Minkowski 行列式、Moore–Penrose 秩稳定、核范数软阈值、酉扩张、Hodge 星算子、外幂 Jordan 型、Davis–Kahan 型残差角估计、电阻度量、Kirchhoff 指数、辛 Cayley 变换、量子协方差、有限域 Gauss 和、Riesz 谱投影及最优能量控制。题面、独立证明、旧题族映射、难度标签和 QA 编码均已同步入库。此状态不代表数学独立终审或 XeLaTeX、PDF 已通过。

当前归一化重复概况：503 种不同归一题面、497 个冗余位置，旧题族还需复核 521 个升阶参数变式。以上为字面结构统计，不代表 1000 道数学命题彼此独立或已通过数学终审。
