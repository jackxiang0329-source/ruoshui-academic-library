# 精进数学分析能力

- 来源：`math-book-translations/图书翻译/精进数学分析能力【Ovidiu Furdui】/`。
- 原 Git 子树 SHA：`636e5d63f701c731e5b6e55c4bc53446743257fd`。
- 源项目原始文件：84；本分支已核对原文件 SHA：83；未迁：1 份历史 PDF。
- 主编译入口：`main.tex` 调用原独立文稿 `精进数学分析能力.tex`，不改写原文。
- 状态：仅完成原文件级校验；出版社排印、数学逐项终校、授权核查及真实 XeLaTeX/PDF 审核尚未通过。
- `.migration-pending` 门禁在人工终验前保持。

保留旧仓库及 Git 历史，不删除原 PDF，不在未审核前发布译著。


## 2026-10-28：十五章 TeX 归并与源代码质检

- 整理目标：第 1—15 章的原 69 份 `chapters/chXX*.tex` 整理为每章一个 `chXX.tex`，本次删除 54 份碎片。原第 8、14 章本来只有独立单文件，继续原样保留；其余 13 章正文按 `content.tex` 原始 `\\input` 顺序归并。
- 每个旧源文件被保存为标记 `% --- BEGIN ORIGINAL chXX*.tex ---` 和 `% --- END ORIGINAL chXX*.tex ---` 之间的可追溯连续文本；仅在拼接时去除文件末尾空白，添加注释标记与分隔空行。不做题目、证明、公式、章节标题、编号、标签的实质修改。
- `content.tex` 原 75 条实物章节和前后编排输入改为 21 条：前言与记号四个文件、十五个章节、参考文献和索引；`main.tex` 及 `精进数学分析能力.tex` 不修改。前 8 章理论题目、后 7 章解答的原始上下文顺序保留。
- 新增 `qa/verify_consolidated_chapters.py`：验证原始 69 片段映射、67 个合并后旧片段的来源标记、15 个单一章标题、TeX 环境开闭数、引用目标与旧文件删除以及主编译入口；可运行 `python3 qa/verify_consolidated_chapters.py`。这只是结构静态检查，不等于内容翻译校勘或 PDF 终验。
- 当前仓库 TeX 数量从原 78 减至 24；历史上 `83/84` 原文件 SHA 的迁移基线仍由原 `main` 保存。新整理分支是源结构重构，不能再将当前字节 SHA 与旧未整理源的 SHA 当作一致。保留 `.migration-pending`，待人工检查、真实 XeLaTeX 两遍排版和版权授权审查完成后才能发布。

## 2026-10-28：卷首与书末无损合订

四份连续卷首 TeX 合并为 `chapters/frontmatter-combined.tex`，两份书末参考文献／索引合并为 `chapters/backmatter-combined.tex`。本书 TeX 由24份减至20份；`content.tex` 的直接 `\input` 由21处减至17处。六份原文件 UTF-8 原文、原Git blob SHA与编排顺序均完整保存；15章正文和旧67段正文归档不变。原 `qa/verify_consolidated_chapters.py` 扩展六份归档的 SHA 检查；不意味着数学终审、XeLaTeX或PDF已通过。`.migration-pending` 继续保留。
