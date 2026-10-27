# 长期记忆

## 《数学分析习题集》(Biler & Witkowski) 项目

- **路径**：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\数学分析习题集【Piotr Biler】\`
- **PDF 原件**：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\原版内容\图书翻译\数学分析较难习题集\Problems in Mathematical Analysis (Piotr Biler, Alfred Witkowski).pdf`（245 页，无文本层，全 OCR）
- **结构**：主文件 `数学分析习题集【Piotr Biler】.tex` + `content.tex` 串联 `chapters/*.tex`
  （`frontmatter` / `preface` / `ch01..ch09` / `answers` / `bibliography` / `index`，共 14 个）
- **编译**：`xelatex` 两遍（脚本 `_build.bat`）；模板三件套 `elegantbook.cls`、`cover.jpg`、`logo-blue.png` 已在项目根

## 项目状态（2026-08-29 全书完成）

- **《数学分析习题集》(Biler & Witkowski) 中文版已全部翻译完成。**
- 题目 1334 题 / 参考答案 1158 条（87%）/ 参考文献 / 索引 / 前置部分均已录入，成品 PDF 153 页，0 错 0 缺字。
- 目录顺序：内容提要 → 译者前言 → 序言 → 第 1–9 章 → 参考答案（总 + 各章分节）→ 参考文献 → 索引。
- **2026-08-29 收尾**：已加全文水印、页眉章节名、习题↔答案双向交叉引用（2349 链接）、
  目录精简（15 条）、删除原书版权页、新增译者前言（959 字）；
  **第四章 4.119–4.215 共 97 题题面已按原书 p58–p67 全部重译**（答案原本即正确，未动）。
  全书质检报告见 **`质检报告.xlsx`**（25 条问题：高 4 / 中 10 / 低 11）。
  成品 **156 页**（页眉/页码会随内容微调，别再引用旧的 148/153/154）。
- **原书页码对照**：p1–p12 前置部分 → `frontmatter.tex`；p13–p18 序言 → `preface.tex`；
  p19–p29 ch1；p30–p38 ch2；p39–p48 ch3；p49–p67 ch4；p68–p82 ch5；p83–p96 ch6；
  p97–p112 ch7；p113–p124 ch8；p125–p146 ch9；p147–p235 参考答案；p236–p245 参考文献+索引。
- 后续若需修订：改对应 `chapters/*.tex` → 运行 `_build.bat`（xelatex 两遍）。
  ⚠ 2026-08-29 已按用户要求清理全部临时文件，**`_stats.py` 等辅助脚本已删除**，
  如需统计/校验题号须重建（原书 PDF 仍在，OCR 流水线见下）。
  编译产物（`.aux` `.bcf` `.log` `.out` `.run.xml` `.toc`）每次编译后也会重新生成，
  归档前记得清掉。
- **原书编号注意**：9.153 在原书中空缺（9.152 后直接到 9.154），不是漏译。

## elegantbook 4.7 经验
- **字段用**：`\title`、`\subtitle`、`\author`、`\institute`、`\date`、`\version`、`\bioinfo{...}{...}`、`\extrainfo{...}`。
- **不要用** 旧字段：`\zhtitle/\zhend/\entitle/\enend/\myquote`（4.7 没有）。
- **`\cover{cover.jpg}` 与 `\logo{logo-blue.png}` 显式声明**，不要试图"修补" `\@cover`/`\@logo`。
- 章节：依旧用 `\chapter` + `\section`，中文 chaptername 重定义为 "第 X 章"。
- 常用宏（项目级）：`\R/\N/\Z/\Q/\C/\CC/\F/\EE/\PP`（数域），`\T`（圆周群）、`\Sp`（球面）、`\cl`（闭包），`\diam/\dist/\supp/\card/\range/\tr/\diag/\sgn/\spn` 等算子，`\e`（Euler 常数）、`\iunit`/`\i`（虚数单位）。
- 中文 + 数学：行内 `$...$` 与中文同行可直接连接，公式可被换行，但 `\C` 之类必须先定义。
- **`Counter too large` 的真根因**：`elegantbook.cls:1281` 的 `\maketitle` 里执行了
  `\pagenumbering{Alph}` 且从不恢复，正文超过 26 页(Z) 就必然崩溃。
  修复：`\maketitle` 后 `\pagenumbering{Roman}`，正文前 `\clearpage` + `\pagenumbering{arabic}`
  （**缺 `\clearpage` 会让第一章落到第 2 页**）。与 chapter 编号无关。
- 卷首/分节标题（参考答案、参考文献、索引等）一律用 `\chapter*{...}` +
  `\markboth{}{}` + `\addcontentsline{toc}{chapter}{...}`；
  若误用 `\chapter{...}` 会占用编号（曾把"参考答案"错编成"第十章"）。

## OCR 流水线（数学扫描件，最终版）
1. **优先用 `_extract.py <起页> <止页> <名字>` 抽出单章子 PDF，再对整个子 PDF 调 GLM-OCR**
   —— 一次调用拿下一整章，比逐页 PNG 快 10 倍以上。
2. GLM-OCR 限制：PDF ≤ 50MB 且 ≤ 100 页（原书 245 页，整本识别会报 HTTP 400）。
3. 中文翻译 → 分块写入 `_chN_partK.tex` / `_ans_partK.tex`
   → `python _merge.py N` / `python _merge_ans.py` 合并（自带平衡与题号校验）。
4. 题号命令：`\prob{N.M}`（题目）、`\ansp{N.M}`（答案）、`\hintp{N.M}`（提示）。
5. GLM-OCR 掉线时可用 `mcp_get_tool_description` 探测是否恢复。

## 录入校验（必做）
- **括号平衡**：统计 `\\[` 必须用 `(?<!\\)\\\[(?!\d)` 排除 LaTeX 换行 `\\[2pt]`，
  否则误报 MISMATCH（第九章踩过）。
- **题号连续性 + 重复性**：合并脚本自动做；`_stats.py` 可随时复查（含"答案题号是否都有
  对应题目"的交叉检查）。
- **逗号/美元符号**：`enumerate` 的 `\item` 里漏一个 `$` 会报
  "`\end{enumerate}` invalid in math mode"，定位看 log 里的 `l.<行号>`。

## 中文环境小坑
- PowerShell 处理中文路径常乱码；改用 Python (`shutil.copy2`) 或 `cmd.exe /c`。
- `_build.bat` 顶部 `chcp 65001 >nul` 防止 cmd 控制台乱码。
- 长公式自动 `\\` 换行：`\allowdisplaybreaks`，`\setlength{\emergencystretch}{1.5em}` 缓解段落 overfull。

## 工具脚本（历史用法，2026-08-29 已随清理删除，需要时按此重建）
- `_build.bat` — **唯一保留**：xelatex 两遍，自动检查 `!` 错误与 Missing character，输出 pass1/pass2 log。
  （它只调 xelatex，不依赖任何 .py，所以清理后仍可正常使用。）
- `_extract.py` — 从原书 PDF 抽指定页区间为子 PDF（供 GLM-OCR 整章识别）。
- `_render.py` — 渲染指定页为 PNG（每页递增 dpi，保证可重复 read_file）。
- `_merge.py N` — 合并第 N 章分片；`_append.py` — 分片追加到已有文件。
- `_merge_ans.py` — 合并参考答案分片（幂等，可重复执行）。
- `_stats.py` — 全书进度统计 + 题目/答案交叉检查。
- `_render_out.py` — 渲染成品 PDF 样张到 `_tmp_out/`。
- `_backup.py` — 备份/恢复 chapters 内容（`python _backup.py restore`）。

## 排版增强经验（2026-08-29）
- **页眉中文章号**：`\thechapter` 是阿拉伯数字；`\zhnum{\arabic{chapter}}` 报
  "is not a LaTeX counter"（要传计数器名）；传 `\zhnumber{chapter}` 虽不报错，
  但 `\markboth` 的 `\protected@xdef` 会把它保护到 shipout 才执行，页眉变"第零章"；
  `\CTEXthechapter` 在本 ctex 版本未定义。
  ✅ 用完全可展开的 `\ifcase\arabic{chapter}` 映射中文数字。
- **双向交叉引用**：`\hypertarget` + `\hyperlink`，**禁用** `\phantomsection`
  （递增 section 计数器，题多时触发 "Counter too large"）；配 `\hypersetup{hidelinks}`
  去红框，保留可点击。给"有答案的题"加链接需脚本按答案题号集合处理。
- **链接检测**：PyMuPDF 中 hyperref 生成 **kind=4 (LINK_NAMED)**，不是 LINK_GOTO(1)。
- **水印**：eso-pic `\AddToShipoutPictureBG` + `gray!16` + `\rotatebox{45}`，
  用颜色混合而非 opacity；封面满版图下水印自然不可见。
- **目录精简**：参考答案 9 个 `\chapter*` → `\section*` 并去掉 `\addcontentsline`，
  `\markboth` 保留供页眉，目录 23 行→15 行。
- **奇偶页眉错乱**：原"偶数页章、奇数页节"，但多数章内无 `\section`，
  奇数页会沿用上一章残留节名 → 改为奇偶页统一用 `\leftmark`（章名）。

## 清理记录（2026-08-29）
已删除：`_ocr/` `_ocr3/` `_tmp/` `_tmp_out/` `_backup/` 五个目录、
10 个 `_*.py` + `fix9153.py`、未被引用的 `base.tex` 与 `scatter.jpg`、
`_xelatex_ver.txt` 及全部编译中间物。删除 `_backup/` 前已逐字节比对确认与源文件 100% 一致。
清理后重新编译 0 错 0 缺字。原书 PDF 在 `..\原版内容\` 下，未受影响。
