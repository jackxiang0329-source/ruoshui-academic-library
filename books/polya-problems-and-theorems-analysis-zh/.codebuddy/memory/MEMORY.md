# 长期记忆 MEMORY.md

## 项目：Pólya–Szegő《数学分析中的问题与定理》中译（两卷完成 + 合订本）
- 两卷中译已全部录入并编译通过（xelatex×2 → 0 错误）。模板 elegantbook（lang=cn, scheme=chinese, 10pt, green）。
- **真实源 PDF（第二卷）**：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\原版内容\图书翻译\数学分析较难习题集\Problems and Theorems in Analysis II.pdf`（405 页，Springer，Billigheimer 译）。同目录 `Problems in Mathematical Analysis II/III.pdf` 是别书，勿混。
- 前置三件套（`frontmatter/translator/preface.tex`）风格：`\chapter*{...}+\markboth+\addcontentsline{toc}{chapter}`。
- **用户排版硬性要求（2026-08-30）**：① 译者前言须注明"AI 辅助翻译完成、人工仅大概抽检"；② 所有中文引号统一用 `""`（U+201C/U+201D），不用直引号/「」。
- 题号锚点 `\problink{X}{n}`/`\ansp{X}{n}`（X=I–IX）；双向点击跳转。

## 工程目录（三并列、各自独立可编译，2026-08-30 重组）
- `第一册/`：Vol I 独立本（3-part，15 题目文件为 `\chapter` 级），261 页。
- `第二册/`：Vol II 独立本（原第二卷子文件夹改名，含 `_src/` 源文抽本），229 页。
- `合订本/`：两卷合并本（`content_all.tex` 组织，Vol I 题目文件降级为 `\section`），475 页。
- 各文件夹有独立 `chapters/` + cls/cover/logo 副本，改任一本不影响其他两本。

## 关键记号（务必沿用）
- 最大项 μ(r)（非 ρ(r)），中心指数 ν(r)，跳跃点 ρ_n，最大模 M(r)，零点数 N(r)，零点模长 r_n。
- 区域哥特字母 `\mathfrak{R}`(主)/`\mathfrak{D}`(补)/`\mathfrak{A}` 等；外半径 `\bar r`；`\Log` 未定义用 `\operatorname{Log}`。

## 第二卷排版要点（改 第二册/数学分析中的问题与定理（第二卷）.tex 时留意）
- 目录显示：已删覆盖 `\thepart` 的 `\renewcommand`，恢复"第四~十部分"；重写 `\tableofcontents` 只设左页眉，修复"目录 目录"重复。
- 目录编号：Part 四/五 用 `\chapter+\section`；Part 六/七/九无分章，对应 `\part` 后加 `\setcounter{section}{0}\renewcommand{\thesection}{\arabic{section}}`；Part 八用 5 个 `\chapter`，其前需 `\renewcommand{\thesection}{\thechapter.\arabic{section}}`；解答各为一 `\chapter`（数论/几何曾误用 `\section*` 已改 `\chapter`）；Part 九附录由 `\paragraph` 改为 `\noindent\textbf{}` 标签。
- `content.tex` 首部分前 `\setcounter{part}{3}` 使 `\part` 渲染为"第四部分"起。

## 环境经验（Windows + PowerShell + 中文路径）
- 中文路径命令行会被 GBK 损坏 → 路径硬编码进 .py 再用 `python xxx.py`；脚本输出写 UTF-8 文件再 read_file。
- OCR 用 GLM-OCR MCP（ocr_image），偶发 SSL 重试；对 Vol II 每页稳定跳过页顶首条，workaround：pypdfium2 渲染+crop 页眉带再 OCR。可用 pypdf、pypdfium2、Pillow、MiKTeX xelatex。

## 用户环境：OpenCode Go 订阅
- 网关 `https://opencode.ai/zen/go/v1`；配置 `C:\Users\zyx12\.config\opencode\opencode.json`。模型含 deepseek-v4-flash/pro、glm-5.x、kimi-k3/k2.7-code、mimo-v2.5/pro、hy3/hy4，默认 `opencode-go/deepseek-v4-flash`。CodeBuddy 侧 `C:\Users\zyx12\.codebuddy\models.json`：`go-*` 走本地代理 `http://127.0.0.1:8787/v1/chat/completions`（apiKey `local-proxy`）。
