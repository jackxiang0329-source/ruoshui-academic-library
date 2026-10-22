# 长期记忆（哥德巴赫猜想：选论 翻译项目）

## 编译环境
- 本机 MiKTeX（路径 `C:\soft\MiKTeX\...`）提供 `xelatex`/`latexmk`。编译命令：
  `xelatex -interaction=nonstopmode 哥德巴赫猜想：选论.tex` 连续两次（生成目录与交叉引用）。
- 书稿目录 `哥德巴赫猜想：选论/` 内的 `elegantbook.cls` 为 **v4.7**（日志：`Document Class: elegantbook 2026/05/01 v4.7`）。
- 命令行中文路径会被 PowerShell 编码搞乱：用 Python 脚本（放在 `C:\Users\zyx12\Desktop\`）切到书稿目录后 `subprocess.run(["xelatex",...])` 编译。辅助脚本：`build_test.py`（编译+报 undefined refs）。

## elegantbook v4.7 适配要点（原 .tex 按旧版 v3 接口写，直接编译会报错）
- 标题块：用 `\subtitle{英文题}` + `\extrainfo{引言/题记}` 代替旧版 `\zhtitle`/`\zhend`/`\entitle`/`\enend`/`\myquote`（v4.7 已无这些宏）。
- `\email{...}` 是**排版命令**（展开为 `\href{\nolinkurl{...}}`），不能在导言区使用（会触发 "Missing \begin{document}"）。邮箱显示在译者前言正文里。
- `\lll`/`\ggg` 与 amssymb 已定义冲突：改用 `\ifdefined\lll\renewcommand...\else\newcommand...\fi`。
- `conjecture` 环境 v4.7 未预定义，需 `\elegantnewtheorem{conjecture}{猜想}{thmstyle}`（与 theorem/lemma 共享计数器）。
- 全书约 94 处 `\tag{...}`：已用 `_fix_tags.py` 把含 `\tag` 的 `\[...\]` 转成 `equation`（含 `\\` 折行者转 `align*`），游离 `\tag` 移回前一个显示式。

## 原书编号结构（Goldbach's Problem: Selected Topics）与中文错位
- 原书第 1 章 = 预备引理与定理（2 级编号：Lemma 1.1, 1.2, Theorem 1.4, 1.5, 1.7 Euler, 1.10 Möbius, 1.19 Legendre, 1.21 Chebyshev, 1.22 Dirichlet, 1.23, 1.24 Siegel–Walfisz；定义填补 1.3/1.6/1.8/1.12/1.15/1.20 等空档）。
- 原书第 3 章 = Vinogradov 证明（2 级：Theorem 3.1 Vinogradov, Lemma 3.2, 3.3, 3.4, Lemma 3.5–3.9, Corollary 3.10, Lemma 3.11, Theorem 3.12, 3.13）。原书第 3 章还有 3 级子节（3.1.3, 3.2.x, 3.3.x）。
- 附录 Helfgott 文章 = 3 级编号（定理 4.1.1, 引理 4.1.2, 引理 4.2.1）。
- 中文把原书第 1 章的预备引理与第 3 章证明全塞进 content.tex 的"Vinogradov 定理的逐步证明"章（第 3 章），导致都印成 3.x，与正文"定理 1.5/引理 1.17/定理 1.24"等引用整体错位。

## 计数器覆盖机制（实现"原书号 + 正确跳转"且不动正文结构）
- Tcolorbox 定理类环境（theorem/lemma/definition/corollary/conjecture/proposition）：在 `\begin{env}` 前临时
  `\makeatletter\renewcommand{\thetcb@cnt@<env>}{<原书号>}\makeatother`，在 `\end{env}` 后恢复
  `\makeatletter\renewcommand{\thetcb@cnt@<env>}{\thechapter.\arabic{tcb@cnt@<env>}}\makeatother`；`\label{<前缀>:<原书号>}` 放在环境首行体内。
- 普通计数器环境（problem/example/exercise）：覆盖 `\theprob`/`\theexam`/`\theexer`（无 `@`，无需 \makeatletter），恢复为 `\thechapter.\arabic{prob}`。
- 已验证：覆盖后 `\label` 捕获字面号，后续环境恢复为默认号（aux 实证 thm:ov→1.7、thm:after→3.3）。
- 标签前缀：theorem→thm, lemma→lem, definition→def, corollary→cor, conjecture→conj, problem→prob, example→exa, exercise→exc。

## 交叉引用层实施状态（2026-09-04）
- content.tex 第 3 章 38 个环境已注入原书号覆盖 + \label（预备 1.1–1.24、问题 2.1、证明 3.1–3.13）。已编译通过、无 undefined refs。
- 附录 app_helfgott.tex 3 个环境覆盖为 4.1.1 / 4.1.2 / 4.2.1。
- ch4/ch5/app_helfgott 全部编号环境已补 \label（编号已正确，无需覆盖）；正文 58 处"定理/引理/定义/推论/问题 C.R"中确有标签者已改为 `词\ref{键}`（保留中文词、仅数字可点击）。
- **重要发现**：中文 ch4/ch5 是压缩/节译——正文引用原书号如"定理 4.34""引理 4.33""定义 4.20""引理 4.21""定理 5.12/5.13"，但中文 ch4 实际只有 3 个定理、ch5 只有 6 个定理，这些高号目标在中文里不存在。故 ch4/ch5 无法做到"原书号 100% 一致"，只能让有目标的引用可点击、无目标者保留原文。
- **公式 `\tag` 引用层（2026-09-04 完成）**：全书 94 个 `\tag` 全部加唯一位置标签 `eq:<文件id>:<序号>`（如 `eq:c:7`），避免局部重复编号导致 multiply-defined。正文 `(X)` 引用用"同文件内最近的前一个同值 `\tag`"就近链接为 `\eqref{...}`（符合局部编号阅读直觉）；仅当 `(` 前（跳过空白）为中文或句中标点（、，。；和）时才转换，排除列表项 `(1)` 开头误伤。共转换 85 处（content 48、ch4b 14、ch5 14、ch4a 3、ch4c 3、app 3）。
  - **清理（2026-09-04）**：经核验实际有 26 个标签未被任何 `\eqref` 引用（此前"94−85=9"算的是引用次数差，85 次引用中有重复指向同一标签），已全部清除。另：ch4/ch5/app 正文 19 处"指向原书但节译未收录"的定理引用（如定理 3.8、引理 4.18、定理 4.4、定义 4.20、引理 5.7、定理 5.12/5.13 等，含夹在已转换 `\ref` 行里的缺失引用）已在导言区定义 `\origmiss`（脚注宏）逐处标注。编译通过、无 undefined/multiply-defined。bug 记录：`(` 前常有空格，guard 须跳过空白取有效前导字符。
- **前言（2026-09-04）**：译者前言扩写到约 800 字，并嵌入译者公众号二维码（`三千弱水杂谈公众号.jpg`，已移入书稿目录，`\includegraphics[width=0.32\textwidth]`）；前言段落专门说明"第 4、5 章高编号原书定理在节译中无对应条目、已在当页脚注标明"，与 `\origmiss` 标注呼应。
- **脚本位置约定**：所有翻译/整理 Python 脚本统一放在 `工具与素材/`（已不在桌面）。辅助脚本：`inject_content.py`（content 覆盖注入）、`label_other.py`（ch4/ch5/app 临时标签→finalize 正式标签）、`conver_refs.py`（正文定理类引用转 \ref）、`eq_refs.py`（公式 \tag 加标签+就近引用）、`build_test.py`（编译+报 undefined refs）、`count_eq.py`（统计 eqref/label 数）、`analyze_refs.py`（分析未引用标签与缺失引用）、`remove_unused_eq.py`（清未用公式标签）、`mark_missing.py`（缺失原书号引用加 \origmiss）、`copy_qr.py`（移动二维码入书稿）、`final_cleanup.py`（桌面/书稿清理）。

## 脚本/路径注意事项
- PowerShell/cmd 会把含中文的路径参数编码搞乱。解决：中文路径写在 Python 脚本内容里，脚本放 `C:\Users\zyx12\Desktop\`，`python 脚本.py` 运行。

## 文件夹整理（2026-09-04）
- 根目录散落临时脚本与 OCR 原文已移入 `工具与素材/`。`工具与素材/备份_编辑前/` 保留编辑前书稿副本。
