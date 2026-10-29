# 《伽罗瓦理论导论》中文翻译工程

> **2026-10-29 历史数学质检无损合订**：原四份 Markdown 审校汇总现由 [`qa-historical-math-audits.md`](qa-historical-math-audits.md) 按原Git Blob完整保存；原17份数学报告的SHA及顺序检验继续有效。此次仅整理历史记录，未修改数学正文，也不代表完整XeLaTeX/PDF出版验收。


原书：David Hernandez、Yves Laszlo，Introduction to Galois Theory，Springer Undergraduate Mathematics Series，2024。
ISBN（纸）：978-3-031-66181-5；ISBN（电子）：978-3-031-66182-2；DOI：10.1007/978-3-031-66182-2。

原始来源：用户提供的 199 页 PDF。原版 PDF 不入 Git。原著版权、翻译和再利用权利归有关权利方所有，本项目保存在私有仓库；对外公开传播及出版应另行取得授权。

排版：官方 ElegantBook 4.7 类文件、TikZ 矢量封面，A4 / XeLaTeX / Noto 或 Fandol CJK 字体。唯一主稿为 main.tex，调用 frontmatter/ 和 chapters/ 的分文件。

## 第二阶段出版文字清理与术语核验（2026-10-26）

在现有正式封面和ElegantBook排版框架上，继续校订第1、2、11、12、13章以及前言、序幕的若干正文段落。清理了残留的“译校说明”、无效图片脚注和夹在习题解答中的修订过程叙述；对习题12.12中指数为2的中间域与二次子域分别命名，重述不成立的原题断言。实质修订记录及数学理由见 [出版编辑第二阶段QA](qa-publication-2026-10-26-archive.md#qa-publication-editorial-pass2-2026-10-26)。

从GitHub主分支按四批回读52份印刷TeX文件并扫描高风险草稿短语和术语异名，所设目标规则未检出正文非注释行残留；七个改动过的内容模块经LaTeX定界符及环境配对静态复核。该结果**不意味着文学逐句终校、全部数学证明独立复证、整书PDF编译或视觉终验通过**。最新两次整书GitHub Actions运行未成功，完整构建仍待排障。

## 正式排印工程进度（2026-10-26）

第二次六批源码复审已覆盖英文原著199/199物理页。当前主稿使用A4、11pt ElegantBook排印设置；新的深蓝金色TikZ封面通过了**独立单页XeLaTeX双遍编译及渲染检查**。`publication-style.tex`统一管理中文段落、公式间距和页眉，`terminology.md`给出数学术语的主译名。

本书现有两套**严格区分的索引**：正文处的 `\index{...}` 通过MakeIndex生成**中文版实际页码的中文术语索引**；`backmatter/index-a/b.tex`是独立的“原著术语索引”，所列数字均为英文原著印刷页码。动态索引生成已通过独立最小测试，整书结果仍待编译。

在本目录运行：

```bash
node qa_publication_preflight.js
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

`latexmk`会按需运行MakeIndex，并多遍更新封面定位、交叉引用、目录与索引。仓库还提供手动触发的 GitHub Actions 工作流 `Galois Chinese Publication Build`（`.github/workflows/galois-publication.yml`）；当Runner可用时，会上传PDF、日志和索引文件供核查。

**实际验收状态：**还没有取得完整ElegantBook全书编译成功及逐页PDF视觉验收的证据；历史肖像复用许可、部分图片的正式接入、逐段文学精校、全部数学证明独立终验仍有阻塞。翻译和公开出版发行的许可也需确认。源码整理完成不等于出版成品已经合格。

## 6 批翻译计划（PDF 物理页）

| 批次 | 物理页 | 原书范围 | 状态 |
|---|---:|---|---|
| 1/6 | 1—22 | 卷首资料、前言、序幕、第 1 章 | 初译已入仓，插图与整书终验未完成 |
| 2/6 | 23—52 | 第 2—3 章：群论与环论 | **第2批中文初译已推送；数学及PDF终验未完成** |
| 3/6 | 53—81（82页后补） | 第 4 章全部；第 5 章 5.1—5.5 及 5.6 定理证明 | **中文初译已提交，质检终验未通过** |
| 4/6 | 83—123（另补82页） | 第6—9章全部，另补录第5章末页 | 中文初译已提交，出版终验未完成 |
| 5/6 | 124—165 | 第10章、第11章、第12章综合习题12.1—12.23全部题文 | **中文初译已推送；出版质量终验未完成** |
| 6/6 | 166—199 | 第13章习题解答、参考文献和原书页码索引 | **中文初译已入库；数学和PDF终验未完成** |

## 第一批（2026-10-25）

- frontmatter/publication.tex：丛书与版权/著录信息；
- frontmatter/preface.tex：前言及注释；
- frontmatter/prologue.tex：伽罗瓦信件与序幕；
- chapters/ch01.tex：第 1 章 1.1 尺规作图、1.2 方程求解，含数学公式、定义、命题与习题；
- figures-audit.md：卷首与第 1 章的原书插图登记，原图尚未正式接入。
- progress.md / quality-check.md / terminology.md：真实断点、质检门槛与术语。

源 PDF 物理 1—22 页对应第 1 批中文初译；尚未进行第 1 批完整逐字终校或全套数学与视觉验收。主文件现已接入第1—13章、前言、参考文献和索引（原版印刷页码）。分六批完成初译与六类独立出版质检不是同一件事。

## 第二批（2026-10-25）

已核对原书 PDF 物理页 23—52（第2章印刷 9—23 页、第3章印刷 25—39 页），并在 GitHub 直接提交以下章节分文件，均已加入 `main.tex` 的 `\input` 序列：

- `chapters/ch02-a.tex`：2.1—2.4 群、商群、交换群、正合序列；
- `chapters/ch02-b.tex`：2.5—2.7 群作用、对称群、可解群；
- `chapters/ch03-a.tex`：3.1—3.4 环、多项式、域同态、商环；
- `chapters/ch03-b.tex`：3.5—3.7 特征、理想、自由模；
- `chapters/ch03-c.tex`：3.8—3.9 中国剩余引理、弗罗贝尼乌斯同态。

数学疑点、源版印刷问题及原图处理状态记录于 `quality-check.md` 和 `figures-audit.md`。中文源码初译已经覆盖本批源页，但没有完成全批逐式独立复核、XeLaTeX/PDF 成品验证，不能把“已入稿”等同“出版完成”。

**第三批接续：PDF 物理第 53 页，第 4 章开头。**

## 第三批（2026-10-25）

按原 PDF **物理53—81页（印刷41—70页）**连续初译，原遗漏第82页已在第四批补入，并把以下6个分文件加入 ElegantBook 主稿：

- `chapters/ch04-a.tex`：第4章4.1—4.4前段（域上代数、代数同态、次数、添根域、代数元）。
- `chapters/ch04-b.tex`：4.4后段与4.5—4.6（刘维尔数、超越次数、极小多项式、代数元子域）。
- `chapters/ch04-c.tex`：4.7—4.10（代数闭包、施泰尼茨定理、同态延拓、分裂域）。
- `chapters/ch05-a.tex`：第5章5.1—5.2（有限域、有限域自同构与弗罗贝尼乌斯），以及5.3引言。
- `chapters/ch05-b.tex`：5.3—5.4（伯利坎普算法及完美域的代数扩张）。
- `chapters/ch05-c.tex`：5.4末尾、5.5与5.6至本原元定理5.6.2完整证明。

**纠偏：原PDF物理第82页为第5章末页，已补录ch05-d.tex；第83页实际开始第6章。**

已更新 `progress.md`、`quality-check.md`、`terminology.md`、`figures-audit.md`；第4章及第5章原书人物肖像共6幅尚未正式入稿，数学源文二审、实际XeLaTeX编译和PDF逐页终验也没有通过。新增源码直接存 GitHub，原版PDF不入 Git，本地不创建译稿或交付文件。

## 第四批（2026-10-25）

原PDF物理83—123页的第6—9章已译入 ch06-a/b、ch07-a/b、ch08-a/b/c、ch09-a/b/c/d.tex；另补第82页ch05-d.tex。十二个文件均接入ElegantBook主稿。数学疑误、图像缺失与未验收项见progress.md、quality-check.md和figures-audit.md。下一真实断点为原PDF物理124页第10章《模p约化》。


## 第五批（2026-10-25）

原PDF **物理124—165页**，正文印刷115—157页。已直接向GitHub提交以下13个新的UTF-8 LaTeX分文件并接入 ElegantBook 主稿：

- 第10章《模 p 约化》：chapters/ch10-a.tex、ch10-b.tex、ch10-c.tex（§§10.1—10.7）；
- 第11章《补充知识》：chapters/ch11-a.tex、ch11-b.tex、ch11-c.tex、ch11-d.tex、ch11-e.tex（§§11.1—11.6）；
- 第12章《复习习题》：chapters/ch12-a.tex、ch12-b.tex、ch12-c.tex、ch12-d.tex、ch12-e.tex（习题12.1—12.23，保留分问与关键公式）。

原书第13章《Solutions to Exercises》确实从PDF物理第166页（印刷159页）开始，因此第6批无须再处理第12章题干。

更新的数学疑误、原版过时研究表述、图片版权及待编译事项详见 quality-check.md、figures-audit.md、terminology.md 与 progress.md。本批状态仅为**中文初译代码已入GitHub**：不等于全部内容出版级逐式二审、不等于生成了中文PDF。未在本地创建翻译交付文件。

## 第六批（2026-10-25）：六批初译完成

原书PDF物理166—199页（书内印刷159—193页）已全部对应中文LaTeX：

- 第13章：chapters/ch13-a.tex 至 chapters/ch13-f.tex，包含19组前述章节习题简答，及复习习题12.1—12.23全部分问题解答（原PDF166—195页）。
- 参考文献：backmatter/references.tex，原书15条文献（PDF196页），保留原作者、正式英文题名和引用键。
- 主题索引：backmatter/index-a.tex、index-b.tex，覆盖原著索引PDF197—199页。**索引保留原书印刷页码（191—193页所列词条的引用数字），不是未来中文版排版页码。**
- 全书主文件main.tex已接入全部六批译稿；翻译文本覆盖原PDF1—199物理页，包括第四批补录的第82页。

已建立第六批质量记录，包括原书漏列二面体群四阶子群、复合域群与商群混用、超越性证明疑点及参考文献[Bou23]年份一致性等。图像版权/复刻、全部数学严格独立校验和真实XeLaTeX双遍编译/逐页PDF视觉质检均**尚未通过或尚未执行**。请勿将“六批译文初稿已提交”误作“正式出版级成品PDF已完工”。

全部新增代码经GitHub连接直接存入私有仓库；没有在本地生成TeX/PDF/ZIP交付文件。

## 重建说明（本轮不在本地生成 PDF）

在具备 ElegantBook 所需依赖的 TeX Live 环境，可于本目录运行：

    node qa_publication_preflight.js
    latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex

本轮仅直接提交 GitHub 源文件，不宣称已完成 PDF 构建、发布或终验。

## 2026-10-28：整章合并与旧版原文逐片回归

- 在独立整合 PR 中，第2—13章原42份按小节分拆的 `chXX-a/b/c…tex` 合为12份 `ch02.tex`—`ch13.tex`；第1章原文件 `ch01.tex` 保持不变。原书索引`backmatter/index-a.tex`与`index-b.tex`并为`backmatter/index.tex`，参考文献与图形、封面不修改。全书 `.tex` 文件原52份，现为**21份，净减少31份**。
- 42份章节和2份索引均按主稿原有 `\\input` 顺序合并，旧段落通过 `% --- BEGIN ORIGINAL 原文件名 ---` / `% --- END ORIGINAL 原文件名 ---` 显式可追溯；与合并前主分支的44份原文件逐一回读比较，正文文本**完全一致（仅删除每个旧文件结尾空白）**。正文数学内容、公式、题号与译校内容未作语义修改。
- 原 `main.tex` 的51条实物输入收敛为20条：1套出版样式、1份封面、3份前言、13章正文、参考文献和索引；旧文件路径在编译入口均不再引用。合并后的各章恰有1条章标题，数学环境开闭计数相符。
- `qa_publication_preflight.js` 将原51个模块的历史统计预警更新为**20个模块的硬性阻断检查**；新增 `qa_verify_consolidation.py` 检验44个来源片段、章节和索引的标记、20个准确输入路径与顺序。`python3 qa_verify_consolidation.py --compare-baseline` 使用完整Git历史的`git show`，逐片比较整理前提交 `395dacdce16b18332afe1a48007721f358bc5641` 的原文件。普通不带参数的调用只做当前源树结构静态检查。
- **验收边界：**以上属源码级整理和GitHub远端内容对照，并不证明所有质检脚本已经在CI执行通过，更不代表完成真实XeLaTeX构建、199页原著逐页译校、全部数学证明终验或版权许可。`.migration-pending` 标记继续保留；源级核对与合订不等于出版验收，真实整书 CI / PDF 仍需复验。

## 2026-10-28：三份卷首无损合订

按原主稿顺序，将丛书／著录信息、原书前言和序幕的三个独立 TeX 源合入 `frontmatter/frontmatter-combined.tex`。本书 TeX 由21降为19，`main.tex` 直接输入从20降为18。全部三个原Git blob SHA及原UTF-8文本逐段封存，章节、答案、索引的旧归档不变；更新已有 `qa_verify_consolidation.py` 与 `qa_publication_preflight.js` 的归档 SHA 和输入数量门禁。`.migration-pending` 保留，真实全书编译与视觉终验仍未取得成功证据。


## 2026-10-29：书末双索引与参考文献无损合订

- `backmatter/references.tex`、动态中文版 `\\printindex` 的原有命令序列、`backmatter/index.tex` 按原主稿顺序归入 `backmatter/book-endmatter-combined.tex`。旧文献源码1916字节和旧原著页码索引5089字节保留各自原Git SHA和 UTF-8 字节；原索引中的 `index-a`、`index-b` 两组历史分页标记不变。
- `qa_backmatter_archive.py` 提供原始 SHA 校验与按名恢复，并严格确认动态中文索引在文献和原著术语对照之间打印；`qa_verify_consolidation.py` 和 `qa_publication_preflight.js` 继续保持原有内容与18→17处编译入口的静态质量检查，工作流增加专门的 SHA 归档校验。
- 本书 TeX **19→18份**；全仓 **579→578份**。正文13章及其历史原始片段不动，`.migration-pending` 发布门禁不撤销。完整 Python/Node 回归、XeLaTeX、索引页码/ PDF 逐页终审仍需真实运行，不能仅以文本静态检查宣称验收。
