# 《数学图标：二十个关键图像的探索》中文译稿

> **2026-10-29 QA 文件精简**：原三份历史图片审校、出版审校和私有构建交接 Markdown 无损合入 [`qa/historical-qa-and-build.md`](qa/historical-qa-and-build.md)；原 Git Blob SHA-1 和字节长度可由现有 `tools/verify_book_bundles.py` 回归验证。新文件仅为源码归档，数学/PDF 终验仍未通过。


> **审校记录归并（2026-10-27）**：六批原图裁切审校合订于 [`qa/historical-qa-and-build.md#figure-audit-rounds-1-6`](qa/historical-qa-and-build.md#figure-audit-rounds-1-6)，两份出版/润色报告合订于 [`qa/historical-qa-and-build.md#publication-editorial-audit`](qa/historical-qa-and-build.md#publication-editorial-audit)。历史报告正文未作删节，原独立版本保留在 Git 历史。本轮不是原著图片授权、全书数学证明或完整中文 PDF 出版验收。

原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（Mathematical Association of America，2011）。唯一译本底本为用户提供的347页英文原版PDF。仓库为私人审校用途；未确认获原著及配图公开传播、出版或商业使用授权。

## 已完成的首轮源稿录入

- **20章正文及158道章末挑战题**：原著印刷1—260页；文件在`chapters/`下。
- **158道书末解答**：原著印刷261—308页；文件为`solutions/sol01.tex`、`sol06.tex`、`sol11.tex`、`sol16.tex` 四份五章合订稿。原著解答另有孤立编号1.8，而原书第1章原题止于1.7，该段单列、不计入158道。
- **参考文献160条**：原著印刷309—319页。按照原书字母顺序保留学术著作及论文正式题名、作者、期刊、卷期、年份、出版商及原始网址，源稿见已无损并入 `backmatter/references.tex`（160 条参考文献）。
- **中英对照主题索引354个词目与子词目行**：原著印刷321—326页的双栏提取原先误并两对词目，已纠正为354条。原版英文字段与页码源稿保留在`backmatter/source-index-original.tex`；对应中文首轮译名存于`backmatter/index-zh.tex`，由`source-index.tex`作为中英对照索引呈现。**现有索引页码均为英文版原书印刷页码，不是中文版实际页码；中文排序与按中文版重分页的正式索引仍待完成。**
- **作者简介**：原著印刷327页（PDF物理346页），两位作者的中文简介已录入`backmatter/about-authors.tex`。
- **481组原版图像建立了引用和PDF裁切映射**：正文387组、解答附图94组；图号清单及严格预检分别见`tools/extract_figures.py`和`tools/verify_figures.py`。图像建档不表示PNG已生成或图上原文标注已中文化。

主文件`main.tex`依照正文、挑战题、解答、参考文献、原书索引、作者简介的顺序引用。进度见`progress.md`；原书数学及编辑勘误、审校边界见`quality-check.md`；专业术语见`terminology.md`。

## 图片六批专项质检（2026-10-23起）

全481组按 **91 / 75 / 90 / 68 / 63 / 94** 划分六批，依次覆盖正文第1—5、6—9、10—13、14—16、17—20章，最后单独检查全部20章的94组书末解答附图。与数学挑战题解答的6批质检分别记账，不互相冒充。

- **第6/6批解答附图专项质检完成**：对书末S1.1—S20.5实际94组逐图回看原PDF，修订93组裁切坐标（S10.3保留原框），重点恢复S14.4、S15.1、S16.3、S16.8四组原先越界且错过主体的图片，以及S7.1、S8.3、S13.2、S16.2、S16.7等严重缺损。详见[第6批完整94组报告](qa/historical-qa-and-build.md#figure-round-06)。**六批原书裁切层合计481/481组审查，248组曾改框；这并不表示481张PNG已入库或中文版PDF图像出版级验收通过。**
- **第5/6批原PDF裁切核验**：第17—20章63组正文插图按原书逐图检查，修复22组裁切（第17章4、第18章4、第19章3、第20章11），特别恢复17.20的第五枚皇后、18.5的第八种榻榻米铺法、20.12的完整圆弧。参见[第5批逐图质检报告](qa/historical-qa-and-build.md#figure-round-05)。累计前五批387/481组完成原书图号与裁切层核验，确认更正155组，剩余书末94组作为第6批。
- **第4/6批原PDF裁切核验**：第14—16章68组原图对照与裁切检查完毕，修正62组（第14章8组、第15章20组、第16章34组）；重点恢复15.12全部三角剖分、16.31完整7×7点阵、16.32外接圆等。[第4批逐图报告](qa/historical-qa-and-build.md#figure-round-04)。前四批累计原图裁切层324/481组，修订133组，余157组待第5—6批。
- **第3/6批原PDF裁切核验**：完成第10—13章90组，其中40组原图裁切已修复（第10章3、第11章11、第12章全部19、第13章7）；第12章19组原Figure图题全部从图像中剔除。第1—3批合计256/481组完成原书图号与裁切级质检，剩余225组待审；[第三批90组逐图报告](qa/historical-qa-and-build.md#figure-round-03)。
- **第2/6批原PDF裁切核验**：第6—9章75组已检查并修正24组（第6章10、第7章8、第8章3、第9章3），重点复原7.1实物照片、6.16拼图全貌、7.4旁切圆上缘与8.4费马点的分面/顶点；[第二批图像报告](qa/historical-qa-and-build.md#figure-round-02)。前两批累计166/481组原书图号与裁切层已审，剩余315组待审。
- **第1/6批原PDF裁切核验**：完成正文第1—5章91组，修复提取脚本中5.1、5.15、5.17、5.22、5.23、5.24、5.28七处错误，原著图号和修后裁切不含原始图题的检查通过。
- **旧版问题已修**：书末S14.4、S15.1、S16.3、S16.8原先越过PDF页界并漏图的坐标已在第6批依原页完整更正；本轮全481组裁切坐标静态检查无越界。
- [第1批逐图裁切审查报告](qa/historical-qa-and-build.md#figure-round-01)；[无原PDF也能执行的静态映射审查工具](tools/audit_figure_clips.py)。通过所持有的正版347页原PDF执行该工具的 --round/--pdf 选项，可再检查指定批次的页码、图号、边界及空白。
- **尚未完成**：Git树仍无481张PNG，原书图像裁切6批通过不等于中文版PDF全部嵌图、文字中文化或出版级验收完成。下一阶段为私有原书输入、正式三轮编译及逐页终检。

## 私有GitHub完整成书（官方ElegantBook 4.7）

- **原书权威基线**：347页英文PDF SHA-256为 `ad4b1c374a8e47676c1e4c73338dea076d72761c21b4003c5bb4f544119a2473`，官方`elegantbook.cls` Git blob为`ad8bb9ce1d0669c8846cc90708901b823aedb72e`。
- **图片完整性**：`tools/prepare_private_figures.py`按六批校正过的481组坐标从合法持有的原书PDF临时提取图片，并生成图片SHA-256清单；`tools/verify_private_manifest.py`逐文件核验真实性、尺寸与当前裁切源码。`figures/`已经加入项目的`.gitignore`，避免无意提交原书图像。
- **可执行构建入口**：[专用私有GitHub Actions](../../.github/workflows/build-icons-private.yml)；选择`Build Icons of Mathematics from private original`后手动运行，生成7天保存的**未终验PDF Artifact**，不自动发布Release。需要先在本私有仓库附加原著PDF到标签`icons-original-private`的私有Release（资产名`icons-original.pdf`），或设置私密HTTPS授权链接Secret `ICONS_SOURCE_PDF_URL`。
- **完整操作、真实阻断与核对方法**：[私有编译与终验交接说明](qa/historical-qa-and-build.md#private-build-handoff)。目前尚未通过真实三轮XeLaTeX与成品PDF图文检查，不能宣布已出版。

## 2026-10-23：TikZ封面与中文出版行文专项修订

已更新[纯TikZ矢量封面源码](frontmatter/cover-tikz.tex)，保留大标题、英文原名和作者署名，以蓝金几何、二十章星点刻度和黄金螺线构图，**不用位图封面**。已经扫描正文20章、挑战题20份、解答20章中的明确草稿占位词，清理第1章和第6章残留的“文字初译”注释；将第5章“等轴双曲线”统一为“直角双曲线”，首次定义处允许注明同义词。

新增[中文出版源码一致性检查](tools/audit_chinese_publication.py)，覆盖主文件、前后附文、全部章节、挑战题与解答，检查显式草稿语、禁用译名、A4、官方ElegantBook 4.7、纯TikZ封面及缺图时报错等条件，并接入GitHub Actions。详见[本轮出版规范质检报告](qa/historical-qa-and-build.md#publication-round-02)。

**本轮已提交源码修订，不代表已完成出版级终稿**：中文逐字校样、全部数学图证独立验算、481组真实PNG成品嵌图、三轮XeLaTeX成功、目录索引重分页、最终PDF逐页验收及图片版权审核仍未完成。

## 仍未通过的终版门槛

**首轮录入完成不代表出版级终稿完成。** 仍需对数学证明和定义域、图文对应关系、全部术语的人工作最终核验，完成中文词目二次核校并将索引改为准确的中文版页码，检查全部英文图像上的文字，并在真实全书PDF中验证新TikZ封面、目录、图题和页眉页脚。

GitHub项目现仍未把481张PNG二进制图源保存至Git树；严格图像预检和正文/解答两个LaTeX插图宏都将在缺图时阻断PDF发布。**官方ElegantBook 4.7已替换原自制类，且与2026-10-22用户权威ZIP逐字节匹配**；但全书三轮XeLaTeX、实际成品逐页PDF视觉、全部图中文字/版权及干净目录独立复编仍没有成功证据。

按用户本次要求，本轮所有源码、索引、书目和文档变动均直接推送到私有GitHub，**不在本地生成PNG、PDF、ZIP或其他交付文件**。

## TeX 按章归并（2026-10-28，整理分支）

- 原20章正文与20份章末挑战题逐章并入 `chapters/ch01.tex`—`ch20.tex`；每个原段内容按原顺序保留，原挑战题段边界与Git Blob SHA记录于合订源码。
- 20章书末解答按每5章归并为四份 `solutions/sol01.tex`、`sol06.tex`、`sol11.tex`、`sol16.tex`，保留全部原内容及分段SHA；`main.tex` 与三份静态审校脚本已同步调整。
- 原独立片段仍可由主分支合并前的Git历史按SHA恢复；此次改动只对源码组织负责，真实XeLaTeX、配图及PDF验收另计，未经授权不发布。

- 书末资料进一步合订：3份参考文献分段并入 `backmatter/references.tex`；中英文索引各2份合成1份，保留160条文献及354条原文—中文对应词目，并调整对应静态QA。

## 2026-10-29：卷首、书末无损源码归并

- 将 `chapters/preface.tex` 与 `chapters/icons-index.tex` 连续合为 `chapters/frontmatter-combined.tex`；将 `backmatter/references.tex`、`backmatter/source-index.tex` 和 `backmatter/about-authors.tex` 连续合为 `backmatter/book-endmatter-combined.tex`。本书TeX **33→30份**；主入口30→27处 `\\input`。
- 旧5份源码的原始UTF-8字节、Git Blob SHA与顺序按注释段逐字保留，可由 `python3 tools/verify_book_bundles.py` 完整恢复并复算SHA。参考文献160条、双语词目354条的原始源审计仍由现有 `tools/verify_backmatter.py` 执行。
- 单独的 `backmatter/index-zh.tex`（354项）和英文原版 `source-index-original.tex` 均保留，正式中文版索引页码仍需另行编排。20章、158道挑战题和481组图像引用不动；三轮XeLaTeX、原图审计、索引分页与公开版权许可未由本次归并验收。


## 2026-10-29：四项独立出版源码/索引/图片溯源QA可逆合并

将旧 `tools/audit_chinese_publication.py`、`tools/verify_backmatter.py`、`tools/verify_editorial.py`、`tools/verify_private_manifest.py` 四份单独质检脚本完整原文归并至 `tools/verify_source_archive.py`，物理文件 **4→1，净减3**。每份原源码以原Git Blob SHA-1、UTF-8字节大小及全文留存；执行入口先进行SHA与语法核验，再按旧文件名在独立Python进程中运行各原检查，保留源文件相邻模块导入和原有非零失败退出状态。

原 `tools/verify_book_bundles.py`、`tools/extract_figures.py`、`tools/verify_figures.py` 仍是实体文件，未被误删；481张原书图像的私有提取、原PDF授权和SHA校验未放宽。书末材料工作流继续分开执行出版语言、源码、文献/索引三项；私有构建仍独立执行图片manifest与正式编辑检查。

```sh
python3 tools/verify_source_archive.py --verify-only
python3 tools/verify_source_archive.py verify_editorial.py
python3 tools/verify_source_archive.py verify_backmatter.py
# 下面必须已取得/校验481张真实原图和manifest：
python3 tools/verify_source_archive.py verify_private_manifest.py
```

这项仅是源码与自动质量检查的整理，不表示已有新的GitHub Actions成功作业，更不能代替原书图像著作权确认、完整数学论证、中文分页索引和最终PDF逐页审核。
