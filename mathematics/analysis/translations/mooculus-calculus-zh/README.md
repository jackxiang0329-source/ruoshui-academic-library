# MOOCULUS: Calculus — 中文 A4 校订本

> **质检记录合订（2026-10-27）**：原六份“严格质检报告”现见 [第1—6轮合订](qa/qa-history-combined.md#archive-strict-rounds-1-6)，原六份“剩余六轮质检”见 [第11章至全书终检合订](qa/qa-history-combined.md#archive-remaining-rounds-1-6)。各原报告正文无删改，原文件名/独立版本可通过Git历史追溯；合订不等于新的PDF出版验收。

> **补充归并**：六轮后的三份专项复检报告合并见 [后续数学复检](qa/qa-history-combined.md#archive-post-six-audits)；五份成书语言、术语、封面与官方模板迁移记录合并见 [成书润色记录](qa/qa-history-combined.md#archive-publication-polish)，其中[原模板迁移报告](qa/qa-history-combined.md#publication-polish-05)保留原文及具体字体适配历史。原文保留，合订不增加新的校核结论。

此目录保存 2014 年版 **MOOCULUS: Calculus** 的中文 LaTeX 排版工程，采用 **ElegantBook v4.7（字体适配）**。原著 Jim Fowler、Bart Snapp；原书与改编遵守 CC BY-NC-SA 3.0，保留署名、许可与修改历史。

## 进度

- 基线：官方 ElegantBook 适配排版 **144 页 A4**。
- 严格成品质检分六轮，以第一次的 **144 页 PDF 页码**为固定锚点。
- 已完成 **第 1/6 轮：基线页 1–24**。图 1.5 裁切、偶次根极限边界、图号和个别答案方向等已更正；详情见 [第1轮严格质检报告.md](qa/qa-history-combined.md#strict-round-1)。
- 第 2/6 轮检查基线页 25–48；其余范围 49–72、73–96、97–120、121–144。
- 中文项目此前对照的 2014 年原版有 41 个习题节、612 道编号题；题数一致不等于每道已彻底验证。

## 构建

在目录中执行 `bash build.sh`，或 Windows 双击 `build.bat`。依赖 XeLaTeX、常用 TeX Live 包与可用中文字体；会进行 3 次编译以稳定目录。入口：`main.tex`。

GitHub Actions 每次改动源码自动编译，生成 PDF 作为可下载的 **workflow artifact**；不在 Git 历史中反复提交全书 PDF，以免仓库膨胀。

- `chapters/`：16 章中文正文、答案、勘误、索引。
- `figures/`：可复编所需的原图/重绘图。
- `elegantbook.cls`：基于官方 ElegantBook 的环境字体适配文件；`elegantbook_upstream_original.cls`：未修改的官方类原件。
- `qa_math_round1.py`：首轮独立数学检查（不是所有题的形式证明）。
- [第1轮严格质检报告.md](qa/qa-history-combined.md#strict-round-1)：检查证据、修订项、质量边界。

## 后续维护约定

一次质检只修改必要章节/插图，不重复提交整本 PDF ZIP；每轮使用独立 Git commit、对应 QA 报告，并由 CI 输出 PDF 构建成品。发现无法确认的问题记录为待核验而非直接改动正确结论。

## 许可

原教材源码：https://github.com/ASCTech/mooculus/tree/master/public/textbook；许可：https://creativecommons.org/licenses/by-nc-sa/3.0/ 。

## 严格质检第 2/6 轮（原版 PDF 第 25—48 页）
- 第 2.3 节：介值定理与振荡函数插图改为可编辑 TikZ，避免图形裁切。
- 第 3.2 节：幂函数求导的定义域与 n=0 特殊情形；第 4 章：费马定理内点条件及端点检查。
- 82 项专项数学检查通过，上一轮检查持续保留。
- 代码化图形：figures/fig2_8_oscillate.tikz.tex、figures/fig2_9_ivt.tikz.tex。直接用 XeLaTeX 即可构建，无需额外生成图片。

## 严格质检第 3/6 轮（原版 PDF 第 49—72 页）
- 第 5—8 章局部范围：链式法则、对数、反三角函数与洛必达法则相关的域条件和端点可导性复核。
- 修复 6.1 节嵌套根式例题零点导数、7.1 节弧度制错误示例，补充多个习题的原始定义域。
- 删除第 8 章图 8.1—8.4 在 PDF 中重复出现的“图 8.x”标题前缀。
- 临时验证工程独立运行 81 项检查、前三轮历史检查回归通过，XeLaTeX 两遍产出稳定 144 页 A4；GitHub Actions 负责远程成品 PDF Artifact。
- 第 3 轮记录见 [第3轮严格质检报告.md](qa/qa-history-combined.md#strict-round-3)，可运行 `python3 qa_math_rounds.py 3` 检验核心公式子集；下轮继续原版第 73—96 页。

### CI 字体兼容（第3轮）
GitHub Actions 由于缺少 `newtx` 附带的 TeXGyreTermesX 字形，曾出现 fontspec 字体找不到的错误；已把字体适配版 `elegantbook.cls` 的西文主字体设置为 `Liberation Serif`，无衬线字体为 `Liberation Sans`。CI 预装步骤安装 `fonts-liberation`；官方未改动类文件继续保留。本地临时复编 144 页 A4，等待 Actions 重新确认。

### 完整官方模板字体符号依赖（第3轮 CI 修订）
远程 XeLaTeX 在字体适配后继续检测到 `bbding.sty` 缺失；官方 ElegantBook 还引用 `adforn`。GitHub workflow 已增加 `texlive-fonts-extra`，提供这类字体与装饰宏包；官方未改动类文件和数学源码仍保持原状。CI 通过状态应以 GitHub Actions 日志为准。

## 严格质检第 4/6 轮（原始成品 PDF 第 73—96 页）
- 第 8.3、9.2、10.2、10.3 节四幅插图改为可编辑中文 TikZ，去除英文残留；第 9 章图题移除重复旧图号，并校正圆柱半径示意。
- 中值定理应用补充连续性、可导性假设；第 11.2 节欧拉迭代题逐步舍入的正确值为 **2.31**，原书完整精度计算为 **2.30**。
- 可复核脚本：`python3 qa_math_rounds.py 4`；逐项说明：[第4轮严格质检报告.md](qa/qa-history-combined.md#strict-round-4)。
- 因段落与图形重排，当前合订稿为 **143 页 A4**（原本单独占据一页的第 10.3 节最后一道题已回流）。**第 5、6 轮仍以最初 144 页 PDF 的固定页码为锚点。**
- 所有修改只在 GitHub 保存可编辑源码，PDF 由 GitHub Actions 作为构建 Artifact 提供，不重复提交压缩包或 PDF。

## 严格质检第 5/6 轮（最初 PDF 第 97—120 页）
- 完成第 12—15 章与相应参考答案的本轮逐页检查（24/24 页），累计已核查最初的 120/144 页。
- 第 12.1 节补有向积分条件；第 13.1 节第 19、20 题补含奇点积分的精确定义域；第 15.2 节弧长插图改为中文可编辑 TikZ，半圆周长采用内缩区间极限说明。
- 缩小 12.2 节黎曼和示意图，避免其末尾三道题单独占据一页；配图仍可辨。
- 110 项独立数学复算通过，包含第 13.1 节 14 道定积分；仓库新增 `qa_math_round5.py` 以便复核代表性计算。详见 [第5轮严格质检报告.md](qa/qa-history-combined.md#strict-round-5)。
- 始终以**最初 144 页 PDF**为六轮检查的固定页码锚点；重排后的页数可能改变，必须以最终 GitHub Actions 为准。
- **遵照维护约定，仅推送 GitHub 源码、插图及 QA 报告，不创建本地交付 PDF/ZIP。**
- 下一轮（第 6/6 轮）：原始第 121—144 页及整书交叉复核。

## 严格质检第 6/6 轮（最初 144 页成品的第 121—144 页）
- 六轮固定页码范围 **1—24、25—48、49—72、73—96、97—120、121—144 页**，现已完成 **144/144 页成品质检**，不随排版变化重设范围。
- 最终轮复核参考答案、集中勘误、习题覆盖表和索引；中文索引合并重复的“竖直渐近线”，版权与版本说明移除过时的本地 ZIP 交付措辞，第 12.1 节累积函数统一采用 `F'(x)=f(x)` 判断增减。
- 新增 `qa_math_round6.py`：逐节解析全部 41 节、612 道外层习题的答案数量，核对题量表、图片资源与数学勘误，并抽查代表性计算；此前 1—5 轮脚本继续保留。详见 [第6轮严格质检报告.md](qa/qa-history-combined.md#strict-round-6)。
- **质量边界**：612 道是题量/答案对应检查，不代表所有 612 道题的全部步骤经过严格独立证明；后续勘误继续以 GitHub 增量提交。
- 仅保留 GitHub 中可复编的源码、检查和记录。成品 PDF 由 GitHub Actions 生成并以 Artifact 提供；不提交或制作本地 PDF/ZIP 交付文件。

## 正式成书润色与 LaTeX 封面

- **正式封面**：`front_cover.tex`，纯 LaTeX/TikZ 设计，深蓝与暖金色，原著作者署名保留。
- **统一术语**：`术语与中文行文规范.md`，规定常用数学译名、特定概念区分和中文教材的行文原则。
- **正文润色**：清理学生用正文中的草稿、审校过程叙述及多余英文编辑说明；重要数学条件和勘误保留为规范的“说明”及书末“校勘记”。
- **读者阅读顺序**：第 0—15 章正文与参考答案均按原顺序排列；QA 专用 `chapters/exercise_coverage_audit.tex` 留在仓库、但不进入正式 PDF。
- **自动质量门禁**：`qa_editorial.py` 检查印刷正文的草稿残留、术语、封面、章节和答案顺序，随后 GitHub Actions 运行历轮数学脚本并三次 XeLaTeX 生成 PDF。
- **修订详情**：[成书润色与封面修订记录](qa/qa-history-combined.md#publication-polish-03)；不提交或生成本地成品 PDF/ZIP，最终 PDF 由 GitHub Actions Artifact 提供。

## 2026-10-28 答案合订源码维护（源码合订）

- 原来的 `answers_0_2_zh.tex`、`answers_3_5_zh.tex`、`answers_6_8_zh.tex`、`answers_9_11_zh.tex` 与 `answers_12_15.tex` 共五份答案文件，按主文件原顺序全文合订为 `chapters/answers_00_15.tex`。
- 保留五个原章标题、41个答案节及按原顺序对应的612道习题答案，全部正文及数学公式不作改写。该书 TeX 文件 **33→29（净减4）**。
- `qa_answer_consolidation_manifest.json` 与 `qa_verify_answer_consolidation.py` 记录旧 Git blob SHA 和长度，检测历史片段全文、顺序及新 TeX 依赖；原六轮及专项数学 QA 一并更新为唯一答案输入。
- `build.sh` 和原有 GitHub Actions 将源完整性检查放在数学/排印构建之前。原 PDF 是否可通过全部数学 QA、三遍 XeLaTeX、图形检查及出版验证均待再次实际执行；不擅自认定出版质量通过。

## 2026-10-29：读者版书末校勘和索引无损合订

原 `chapters/errata_final6.tex` 与 `chapters/index_zh.tex` 连续合入 `chapters/reader-backmatter-combined.tex`，原书和译稿的校勘条目、中文术语与原著页码保持不变。两份原Git Blob SHA及原始UTF-8字节均被注释标记保存；全书TeX由29降至28，主稿TeX调用20降至19。`python3 qa_reader_backmatter_archive.py` 复算历史SHA和顺序；原 `qa_editorial.py`、目前通过 `qa_remaining_archive.py qa_remaining_6_final.py` 执行的历史全书终检、`qa_math_round6.py` 均可复原归档片段，仍保留原有数学与出版语言检查。习题覆盖表保持QA专用，不进入读者版PDF。完整Python/LaTeX/PDF尚需后续验收。


## 2026-10-29：全部历史四组校订记录无损合订

严格质检六轮、剩余六轮、六轮后专项复检、成书润色等四份已有阶段合订，现再次无损归并于 [统一原始QA记录](qa/qa-history-combined.md)。每份旧Markdown原始Git Blob SHA和全部字节均保留，可从归档精确恢复，旧锚点如 `#strict-round-1`、`#publication-polish-05` 继续可访问。编辑质检入口 `qa_editorial.py` 新增独立SHA与来源顺序检查。**本书并未因删文件而改变数学公式、译文、封面、PDF或出版质量结论。**


## 2026-10-29：六轮 Python 数学质检程序合订

将原 `qa_math_round1.py` 至 `qa_math_round6.py` 的全部原始源码逐字归档至 `qa_math_rounds.py`；运行 `python3 qa_math_rounds.py --verify-only` 可复核每份历史原始 Git Blob SHA-1／字节长度。运行 `python3 qa_math_rounds.py` 执行全部六轮，或 `python3 qa_math_rounds.py 3` 单独运行第三轮。独立数学断言未删减，工作流改用新入口；原文件及版本可从 Git 历史恢复。此源代码整理**不代表全书数学、XeLaTeX 或 PDF 出版验收通过**。


## 2026-10-29 六轮后3份专项数学回归归档

原 `qa_math_post6.py`（定义域、相关变化率和极值）、`qa_math_post6_round2.py`（第8.1节49道极限题）、`qa_math_post6_round3.py`（第10章31道牛顿/Euler/中值定理相关题）已逐字归并至 `qa_math_post6_archive.py`（3→1）。所有旧源码、Git blob SHA-1、UTF-8长度保留，提供原文件名定点执行，每项在隔离 Python 子进程中运行、保留原 `__file__` 与工作目录。可运行 `python3 qa_math_post6_archive.py --verify-only` 检验源档，或运行 `python3 qa_math_post6_archive.py` 执行三份原数学检查，亦可附 `qa_math_post6_round2.py` 仅执行49题极限。GitHub Actions工作流仍单独区分三项检查和失败步骤，不削弱原有答案、数学、PDF门禁；仍需真实运行成功和三遍 XeLaTeX、PDF逐页核验，未获得日志时不得宣称验收通过。


## 2026-10-29 第11—15章及全书终检六份 Python QA 无损整理

历史 `qa_remaining_1_ch11.py` 至 `qa_remaining_5_ch15.py` 和 `qa_remaining_6_final.py` 六份原始数学、源稿与全书出版语言检查已原样归入 `qa_remaining_archive.py`，**6→1，减少5个仓库物理文件**。每份源码、历史Git blob SHA-1与UTF-8字节大小保留，执行前逐一核验。原末项检查会断言六份历史脚本都确实存在；为不改变这项断言，运行器只在执行期间用完全一致的原始字节临时恢复六个旧脚本，逐项启动独立Python进程，并在结束或检查抛异常时删除自己创建的临时文件。若同名文件已存在但内容不同，立即失败，不会覆盖或删除它。若机器被强制终止，可能留下临时恢复文件，应在独立检出目录运行。

```sh
python3 qa_remaining_archive.py --verify-only
python3 qa_remaining_archive.py
python3 qa_remaining_archive.py qa_remaining_6_final.py
```

主构建工作流依旧逐项运行六个旧名代表的测试；书末材料专项工作流只运行全书终检，保留分项失败语义。完整数学、译本全书XeLaTeX三轮和PDF页图终验须依靠真实成功运行日志，不能由SHA检查替代。

### 2026-10-29：第0—5章TeX可逆合订（6→2）

本书 `chapters/ch00_functions.tex` 至 `chapters/ch05_product_quotient.tex` 六份连续原稿按章节顺序合入 `chapters/chapters-00-02.tex` 与 `chapters/chapters-03-05.tex` 两份。保留每份旧 Git Blob SHA-1、UTF-8 原始字节数和独立 BEGIN/END 标记；`qa_editorial.py` 新增 **6/6原字节恢复**、顺序/旧路径及16章逻辑入口检查，`main.tex` 改为依序输入两个合订块。教材章节与习题、公式、插图未删改，本书TeX净减 **4份**。GitHub Actions runner 在执行步骤前失败（Issue #41），故目前只证实静态源完整性，**不代表数学、XeLaTeX或PDF终验收通过**。

## 2026-11-30 第6—15章正式正文合订

10份原正文合并为 `chapters/chapters-06-10.tex` 与 `chapters/chapters-11-15.tex`，净减8；整书0—15章现在只用四个连续正文文件。回读逐段计算Git blob SHA，16/16原章节一致（含此前六章）。答案、插图、术语与数学内容不变。原检查脚本通过现有 `qa_reader_backmatter_archive.py` 中的临时复核目录恢复旧章节路径，正式源码树不再生成散文件；同步校正答案静态检查的实际导入数量（四个正文、答案和书末共六项）。新版Python检查器与实际XeLaTeX仍待执行。

## 公共排版依赖（2026-12-16）

现行 `elegantbook.cls` 已改为指向 [根公共模板](../../../../vendor/shared-book-assets/elegantbook-56c7dc44.cls) 的相对 Git 符号链接；原类文件 Git Blob SHA `56c7dc4498983ffe55f59159edb147a754e84139` 保持一致。整理前提交 `4304ad31d5edb2391f929f1f38e5b45ce03f2a1a`。原始官方类、备用类、书稿、图形和历史质检不变（如项目原有）。Windows 检出须支持符号链接，独立分发须解引用；本次仅验证结构及类文件字节一致性，不代表重新编译通过。
