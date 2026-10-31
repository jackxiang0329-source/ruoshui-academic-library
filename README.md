# 物理翻译｜物理数学方法：习题与问题

中文译稿（私人学习研究项目）。原著：Giampaolo Cicogna, *Exercises and Problems in Mathematical Methods of Physics*, Springer, 2018, DOI: 10.1007/978-3-319-76165-7。

> 本仓库为 **Private**。原著与翻译受版权约束，不经授权不得公开复制、发布、转载或发行；不收录原始 PDF。书中题号、页码、原始答案与译者展开的独立解析要明确区分。

## 出版排版与交付

- 官方 ElegantBook 4.7，A4，XeLaTeX，简体中文；不使用非官方同名替代类。
- `main.tex` 为唯一权威整书入口，分章节 `\input`，每题保留原著编号。
- Git 只保存可维护的 TeX/矢量图/质检材料；PDF 由 GitHub Actions 构建并作为受控 Artifact 保存，不存本地交付文件。
- **六批翻译** 是内容推进的六次交付，**六类质检** 是独立验收维度，二者不能混淆。
- 详细范围见 [六批计划](docs/six-pass-plan.md)、[进度](progress.md)、[质量检查](quality-check.md)、[术语](terminology.md) 和 [原书核对](source-audit.md)。

## 编译

在有 TeX Live、Noto CJK 字体和 XeLaTeX 的环境中：`latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。GitHub Actions 成功运行后到 Actions 页下载 PDF。**未成功运行前，不宣称 PDF 已验收。**

## 项目约定

继续工作前先读取 `AGENTS.md`、`progress.md` 与 `quality-check.md`，按真实仓库提交和核验断点前进。翻译包含正文、前言、题目、全部小问、原书答案、图表及参考文献；与原书不同的扩展推导必须标记为“译校补解”并复核。

## 翻译与构建最新状态（2026-10-30）
第 1 批已录入习题 1.1–1.41；第 2 批首轮已录入习题 1.42–1.132（91 道），附逐题中文补解。下一断点为第四章习题 4.13，参阅 [进度](progress.md) 与 [独立质检](quality-check.md)。GitHub Actions 发生 runner 执行前失败，[Issue #1](https://github.com/jackxiang0329-source/ruoshui-physics-trans/issues/1) 跟踪；不得把 TeX 源码入库等同正式 PDF 成功。


## 第 3 批阶段更新
已开始第 2 章复变量函数 §2.1，完成习题 2.1—2.48 的中文题干与译校补解，累计首轮 323 题（第三章已到 3.131，第四章已到 4.12），下一断点为 **4.13**。详见 [progress.md](progress.md)；版权与 PDF 质量门槛不变。


第三章现已初录 3.1—3.131 题目及独立译校解答，累计全书 323 道。全部源码直接推送 GitHub；原著答案逐条核验、数学终审和 A4 PDF 编译仍未完成。


## 第 4/6 批最新断点
第三章已连续首轮录入 **3.1—3.131（131 题/131 份独立译校补解）**；全书累计 **323 题**。下一题 **4.13**。3.62 原印 Dirac 梳系数疑点与 3.63 柯西核归一化问题已登记，正式数学终审及 ElegantBook A4 PDF 均未完成。


## 第 5/6 批启动：2026-10-30
本轮一次提交第三章 3.90—3.131 共 42 道题与独立解析，并启动第四章 4.1—4.12 共 12 道题与独立解析。全书目前首轮累计 **323 题/323 解**，第四章下一断点 **4.13**。本轮所有新增文件已接入 ElegantBook 主稿；仍需原作者附录答案逐条译校、全部插图质检、数学独立终审和实际 GitHub Actions XeLaTeX A4 PDF 验收。详见 progress.md、quality-check.md 及 errata.md。


## 2026-10-31 第五批扩展（以本段为权威新状态）
第 4 章 4.13—4.39 已追加 27 道题与 27 份独立译校解析；第四章 4.1—4.39 全部 39 对编号题首轮覆盖完毕。全书现为 **350 道编号题及 350 份同号独立译校补解**。**下一断点：原书 Answers and Solutions，PDF p.152／原印 p.145**。书末作者答案、原图、二次独立数学验算和 ElegantBook A4 XeLaTeX PDF 实际构建仍未完成。详见 progress.md、quality-check.md、errata.md。


## 2026-10-31 原作者答案附录启动
原书 *Answers and Solutions* 首批从原印 pp.145—148／PDF pp.152—155 译录 **19 个实际存在的答案条目**，置于 `appendices/author-answers-ch1-a.tex`；与此前 350 份独立解析严格分开。下一断点 **原书作者答案 1.26（PDF p.156）**。PDF 和出版级数学质检仍待完成。

作者答案附录第二段已增补原印 pp.149—151 的 26 条，当前原书作者答文累计 **45 条**（不计入新增题数）。下一断点作者答案 1.59（PDF p.159）。


## 2026-10-31 大批次完成作者答案及书目首轮录入
原作者书末 Answers and Solutions 原印145—179页（PDF152—186页）已按原印稀疏题号首轮译出 **272个不同题号的实际答案条目**（原书共273次标题，其中1.109重复）。本轮新增227个，按源书标题逐项比对无漏号。Bibliography 原印181—182页共 **29条** 已翻录。新增文件全在 `appendices/`，与350份独立解析分开。后续集中严格数学质检、图形/非编号及远端ElegantBook A4 PDF构建；不能称出版终审已经完成。

## 2026-10-31 八幅原书编号图的 TikZ 续录与数学复核
已按 PDF 原页确认并用 TikZ 初步重绘原书 Fig. 2.1—2.8（8组，含2.5/2.8分面板），源码在 figures/，插入第2章相应题目附近；figure-audit.md 给出逐图来源与未验收项。补严谨证明 1.108 强连续但不范数连续；订正作者答案 2.31 的前轮公式誊录。新增脚本 scripts/check_source_figures.py 并纳入源码覆盖检查。原文未编号图示、TeX编译、A4 PDF和全书二次独立数学验算仍未完成。

## 2026-10-31 第二章非编号说明补译
已对照源书 PDF pp.66—80（原印 pp.57—71），补译此前压缩的分支割线引入、积分闭路提示、2.39 高度 $2\pi i$ 的矩形路线、2.44—2.47 保角映射说明与提示，并将译者导读与原作者正文明确区分。详见 progress.md、quality-check.md、source-audit.md。