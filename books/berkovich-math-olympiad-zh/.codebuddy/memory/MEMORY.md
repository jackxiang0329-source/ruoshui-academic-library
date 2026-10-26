# 长期记忆：俄罗斯数学竞赛讲义翻译项目

## 项目位置
- 工作区 A（戈尔巴乔夫等）：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\俄罗斯大学数学竞赛讲义`
- 工作区 B（贝尔科维奇，2026-09-03 启用）：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\俄语图书`
- 源 PDF：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\原版内容\图书翻译\俄语习题\竞赛教辅`（多本扫描件，无文本层）
- 模板来源：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译完毕\竞赛试题\莫斯科大学数学竞赛试题`
- 文件夹命名陷阱：用「戈尔巴乔夫」（乔夫，29 文件）；勿用「戈尔巴切夫」（切夫，残目录）。

## ⚠️ 取字方案（2026-09-03 二次更新，重要）
- **首选：`read_file` 直接读渲染出的 png**（多模态直读）。曾一度报 "does not support images" 不可用，
  后已恢复（第 5 章全程用直读完成）。直读对公式的识别质量远高于 OCR，**优先使用**。
- 直读不可用时才用 OCR；OCR 对"整行仅一个宽幅长公式"的行必判为 `label: image` 拒识，
  且改 dpi、裁窄条、水平切段、逐行切开**均无效**——此时应换回直读，不要空耗。
- GLM-OCR MCP 工具 `ocr_image` 走系统代理 `127.0.0.1:22921`，代理未启动时报 `ProxyError`，**不可用**。
- 可用方案：`C:\mbuild4\_ocr_direct.py <png>`——用 `requests.Session(); s.trust_env=False` 绕过代理直连 `https://open.bigmodel.cn/api/paas/v4/layout_parsing`（model=`glm-ocr`，payload={"model":…, "file": data_uri}）。结果存为同名 `.md`。
- ⚠️ 该脚本 `print(md)` 会因 GBK 崩（西里尔/中文），**执行时重定向到 .out，再用 read_file 读 .md**。
- 本机无 tesseract/paddleocr/easyocr/pytesseract（2026-09-03 探测确认），只有 PIL/fitz 可用。

## 用户协作偏好（翻译录入）
- **必须逐页录入**：按源 PDF 页码顺序一页一页处理（先渲染整章 → 逐页 OCR → 逐页写入）。
- **不要一章的“题目+答案”同时翻译**：分轮做，先录完题目段，再录提示段，最后录答案段；理由是效率高且不易错。

## 编译与渲染工作流（已验证）
- 中文路径会被 GBK 吞掉。用 `C:\Users\zyx12\copy3.py`（读 `target.txt` 真工程路径）整目录复制到 ASCII 路径 `C:\mbuild4`，再 `cmd /c "cd /d C:\mbuild4 && xelatex -interaction=nonstopmode Gorbachev.tex > g1.out 2>&1 & xelatex ... > g2.out"`。戈尔巴乔夫单书验证用 `C:\Users\zyx12\build_gor.py`（复制 mbuild4 双遍 xelatex，报错误/缺字/悬空引用）。
- ⚠️ `C:\Users\zyx12\copy.py` 会遮蔽标准库 `copy`；渲染/求解脚本须放 `C:\mbuild4` 运行。
- 源 PDF 须 `get_pixmap(dpi≥250)` 渲染成小 PDF（≤50MB、≤100 页）后用 GLM-OCR `ocr_image` 识别（printed 页码≈PDF 页序+1）。极短/表格答案常被 OCR 整行跳过，需据题目推导或单页极窄渲染。
- 环境钩子：python 启动自动把工程同步到 `C:\mbuild4`。

## 字体（最关键，反复踩坑）
- 正确配置：elegantbook 默认 `chinesefont`（SimSun，可嵌入）+ 导言区 `\setmainfont{Times New Roman}`（俄文西里尔）+ `\xeCJKDeclareCharClass{CJK}{"2460 -> "24FF}`（带圈数字①②③）。不要用 `ucharclasses`、不要 `chinesefont=nofont`、绝不用 Noto 可变字体（VF→`Invalid font: -1` 崩溃）。
- 数学模式西里尔用 `\text{\rus{...}}`（`\rus{}` 在数学字体 ntxmi 缺西里尔）。

## 戈尔巴乔夫题集（Gorbachev.tex）状态
- 题目/答案双向交叉引用：题目文件 `ch_secN(M)` 顶层 `\item` 注入 `prob:N.M`，正文 `\hyperref[ans:N.M]`；答案书 `chapters/ch_ans.tex` 每题 `ans:N.M` 可点跳回。
- 题目条件 1–18 节全译完；答案书 §1–§18 全录完（0 错 0 缺字 0 悬空引用，PDF≈1.8MB）。
- 2026-09-02 已补齐 51 条悬空 `ans:N.M`（§3 的 3.7–3.13、§8 的 8.1/8.2/8.9/8.10、§9.9、§10 的 10.87–10.94、§11 一批、§12 的 12.92/12.130），注入脚本 `C:\mbuild4\inject.py`。
- 2026-09-02 收尾完成：补译最后 4 条悬空答案 `ans:13.20`（裂项恒等式 $(a_1-a_2)+2(a_2-a_3)+\dots+na_n=a_1+\dots+a_n$）、`ans:14.160/161/162`（源书为三条独立条目，非合并，已分别加 `\label`）——均经源 PDF 渲染+OCR 核对（§13.20 在源 p456、§14.160–162 在源 p491–493）。编译第三遍稳定：`written=True, missing=0, undefined=0, rerun=0`。早期记录的 `ans:6.95`/`prob:4.55`/`prob:9.70–9.86`/`prob:12.1–12.21` 等悬空项已在前序处理中解决，现编译无 undefined。
- 3 处答案待回源 PDF 核对：§12.92、§3.12、§3.13（OCR 跳过）。

## §16 录入要点
- 16.1–16.14 据题意补全；16.78 题面 $2\cdot2^{9\sqrt x}$ 疑排印。文本 `⇒` 改 `$\Rightarrow$`。

## 贝尔科维奇题集（Berkovich.tex，工作区「俄语图书」）
- ✅ 2026-09-03 全书 34 幅 TikZ 配图完成（第 1、2、4、5、6、7、8 章；第 3、9、10 章源书无图）。
  33 个 `\label{fig:}` + 34 处 `\ref{fig:}`（fig:720 引 2 次），导言区已补 `\usepackage{tikz}`。
  编译 121 页无错无缺字。**教训：TikZ 图插入后必须逐点数值验证**（点在曲线上/垂足垂直/交点真实），
  本模型不支持直接看图，全靠坐标验算（本次修正 6 处：fig:212 交点、fig:215 焦点、fig:216 角度、
  fig:217 垂足、fig:213 切点、fig:44 阴影）。
- 源书：《Задачи студенческих математических олимпиад с указаниями и решениями》，172 页，920 题，十章。作者 Беркович/Федий/Шлыков，2008 Феникс。
- 结构：每章 = `\section*{N.1 题目}` + `\section*{N.2 提示}` + `\section*{N.3 答案与部分解答}`；标签 `prob:N.M`（题目）、`hint:N.M`（提示，回链 `prob:`）、`ans:N.M`（答案，回链 `prob:`）。
- ⚠️ 陷阱：`C:\mbuild4\chapters\` 是**多书共用**目录，`ch_sec1`–`ch_sec10` 同时被 Berkovich.tex 与 Gorbachev.tex 引用。判定归属看内容：Berkovich 十章为 向量代数/解析几何/线性代数/复变与运算微积分/极限连续导数/多元函数积分/微分方程/级数/概率论/1999-2000 竞赛题；`ch_sec5b`、`ch_sec6b`、`ch_sec11`–`18`、`ch_ans` 属戈尔巴乔夫。
- 进度（2026-09-03）：第 1、2 章此前已译完；**第 3 章线性代数**（p55–75，3.1–3.59）、
  **第 4 章复变与运算微积分**（p76–95，4.1–4.55）、**第 5 章极限连续导数**（p96–104，5.1–5.32）、
  **第 6 章多元函数与积分**（p105–122，6.1–6.45）、**第 7 章微分与函数方程**（p123–132，7.1–7.31）、
  **第 8 章级数**（p133–139，8.1–8.18）、**第 9 章概率论**（p140–142，9.1–9.16）、
  **第 10 章 1999–2000 竞赛题**（10.1–10.116）均已逐页译完。全书十章完成，PDF 107 页 1.2MB。
- 源 PDF 章节页码：第 1 章 p5｜第 2 章末 p54｜第 3 章 p55–75｜第 4 章 p76–95｜第 5 章 p96–104｜
  第 6 章 p105–122｜第 7 章 p123–132｜第 8 章 p133–139｜第 9 章 p140–142｜第 10 章自 p143 起。
- 源书未给答案的题：§3 有 10 条、§4 有 13 条、§5 有 1 条（5.14）、§10 有 5 条（10.33/10.59/10.81/10.84/10.90）。第 6、7、8、9 章答案齐全（无 undefined）。
- **10.46 3) 源书答案有误**：源书给 `(e^{-1}-π+2x-2ln|tg(x/2)|)e^{sin x}`，数值验证不满足原方程；录入正确解 `y=sin x(2x-2ln|tg(x/2)|+1-π)` 并附注。
- ⚠️ **`\th` 预定义冲突**：LaTeX 已内置 `\th`（thorn），须先 `\let\th\relax` 再 `\DeclareMathOperator{\th}{th}`；`\sh`/`\ch` 无冲突。
- ⚠️ **文本模式 Unicode 箭头缺字**：`⇒`/`⇔` 在 Times New Roman 缺字形，一律用 `$\Rightarrow$`/`$\Leftrightarrow$`。
- 导言区算子声明：`\tg \ctg \arctg \sh \ch \th`（`\th` 需先 `\let\th\relax`）。
- `\hyperref` 有**四种形态**需注意，只有 `[label]{text}` 正确，其余三种都会编译报错：
  `{label}{text}`、`{label]{text}`、`[label}{text}`。修复脚本：
  `_fix_all_hyperref.py`（遍历所有 ch_secN，修第 1 种）+ `_fix_hyperref_mixed.py`（修第 2、3 种）。
  本章曾因此累计报错 4 次（第 6 章 92 错、第 7 章 19+22 错、第 8 章 16+3 错）。
- ⚠️ **`\hyperref` 必须用方括号**：`\hyperref[label]{文本}`。写成花括号 `\hyperref{label}{文本}`
  会一次引入上百个编译错误（第 6 章曾因此报 92 错）。修复脚本 `C:\mbuild4\_fix_hyperref.py`。
  每写完一段就编译一次，不要攒到最后。
- ⚠️ **OCR 丢行是本项目最大陷阱**：整页 dpi300 的 GLM-OCR 结果几乎每页都漏子题/公式。必须用
  `C:\mbuild4\_crop_page.py`（分段 400–500dpi）复检，可疑处再用 `_split_lines.py`（按行切开）或
  `_crop_rect.py`（按 y 比例裁窄条）精识别。**核对方法：检查子题编号是否连续**（如 1)2)5) 必是漏了 3)4)）。
  宽高比极端的宽条会被 GLM-OCR 判为 image 拒识，须用 `_split_h.py` 水平切段。
- 可用答案/结果反推修正题面 OCR 误识（如 4.2 的 `z₀=1+i` 被四次误识为 `1-i`，靠答案 `z₂=1+3i, S=8` 反推确认）。
- 第 3 章编译：`! errors: 0`、缺字 0；仅 10 条 undefined，均为**源书本身未给答案**的题（3.4、3.11、3.12、3.13、3.21、3.33、3.34、3.38、3.43、3.46），非漏录；另源书未给提示的题为 3.33、3.40、3.52。PDF 781 KB。
- 源 PDF 章节页码：第 1 章起 p5，第 2 章末 p54，第 3 章 p55–p75，第 4 章起 p76（p90 已是 4.19 答案）。
- 导言区需 `\DeclareMathOperator{\tg}{tg}`（第 2 章用了俄式 `\tg`），否则 `Undefined control sequence`。
