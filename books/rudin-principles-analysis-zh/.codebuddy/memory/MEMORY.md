# 长期工作记忆

## 数学分析原理【Rudin】翻译项目

启动于 2026-08-27。

### 项目路径
`C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\数学分析原理【Rudin】`

### 模板结构（与"极限级数"项目一致）
- `数学分析原理.tex` 主文件（中文文件名）
- `content.tex` 前言 + `\input{chapters/chNN}`
- `chapters/chNN.tex` 每章独立
- `base.tex`、`elegantbook.cls` 模板

### 关键约定
- **Rudin 原书编号**：所有定义/定理/命题/推论/例/注记/记号共用统一连续编号（如定义 1.12、定理 1.19、命题 1.14）
- 必须用**手动编号**环境，**不能用 elegantbook 的自动计数器**
- 用自定义环境 `\begin{defthm}{类型}{编号}` 呈现定理框
- elegantbook.cls 已修 `fontupper={}`，tcolorbox 已自带，不要重复加载
- `\urlstyle{rm}` 必加

### PowerShell 中文路径坑
- 命令行**不能传中文路径**（GBK 编码）
- 用 Python 脚本（subprocess）调 xelatex 编译
- 文件操作也走 Python

### 翻译记号（Rudin 重排后）
- $R \to \R$（实数域）
- $J \to \N$（正整数集）
- $\{s_k\} \to (s_k)$ 或 $(s_k)_{k=1}^{\infty}$（序列）
- $C' \to C^1$，$C'' \to C^2$（可微性）
- 与重排者前言一致

### 章节 PDF 起页
- 第 1 章：13（完成）
- 第 2 章：34
- 第 3 章：55
- 第 4 章：88
- 第 5 章：106
- 第 6 章：122
- 第 7 章：144
- 第 8 章：171
- 第 9 章：202
- 第 10 章：242
- 第 11 章：294

### 进度
- 完成：前言、第 1-11 章、参考文献（全书翻译完成，PDF 约 320+ 页，参考文献 309 页起）
- 参考文献位于 chapters/bibliography.tex，英文原样不翻译（Articles + Books 两组），URL 用 \url{}，`\chapter*` + `\addcontentsline` 入目录

### 排版技巧
- 长公式（多项 \qquad 串接）用 `align*` 拆行，不要用 `\allowbreak`（在 glue 处无效）
- Overfull 排查：日志中 Overfull 前有 `[数字]` 标签指示文件——必须看文件标签，不是只看行号
- **交叉引用**（2026-08-28 全面实现）：全部对象/公式/习题已用 \label+\ref。label 前缀：defthm 对象=`thm:<编号>`、习题=`exer:<编号>`、公式=`eq:<编号>`。正文引用格式：对象用 `\ref{thm:9.35}`、公式用 `\eqref{eq:9.90}`、习题用 `\ref{exer:9.12}`。编译需 3 次解析 ref
- **defthm 环境定义坑**：`\newenvironment` 结束部分不能引用 `#1/#2`（报 Illegal parameter number）；tcolorbox `label={thm:#2}` 键的 `#2` 不展开（全变 `thm:`）。正确做法是环境开始处 `\def\@currentlabel{#2}` + `\label`，空编号用 `\ifx\\#2\\\relax` 跳过 label
- **极小 Overfull 修复**：<1pt 的 Overfull 不要靠改措辞（可能恶化），用 `\begin{sloppypar}...\end{sloppypar}` 局部包裹该段落最稳妥，不影响 display 公式。编译 aux 中途取消会损坏（Runaway argument），需删 .aux/.toc/.out 重编
- **公式编号核对**：写完整章后，用临时 Python 脚本扫描所有 `\tag{ch.\d+}`，检查 total/dups/missing 三要素，确保编号连续无重复（第 10 章共 147 个）。脚本用完删除
- **写章前先核对原书编号序列**：逐条列出每节编号公式对应的内容，再动笔，避免整段重写（第 10 章曾因编号错位重写 3 次）
- 多行公式若某行超宽（>50pt Overfull），把过长行改为独立 display 公式或拆行
