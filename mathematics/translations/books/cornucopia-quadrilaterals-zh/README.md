# 四边形的宝库（中文 LaTeX 译稿）

- 原书：Claudi Alsina / Roger B. Nelsen，A Cornucopia of Quadrilaterals，AMS / MAA Press，2020 年（Dolciani 55）。
- 本书单独保存在 books/cornucopia-quadrilaterals-zh 目录，不覆盖同仓库其他作品。
- main.tex：XeLaTeX 主文件，A4、ElegantBook 风格；elegantbook.cls 是同仓库 math-made-visual-cn 的项目版样式副本，不是官方 ElegantLaTeX 原版。
- chapters/preface.tex：已译前言。
- chapters/ch01.tex：第 1 章 §1.1—§1.8 合并为一个可编辑 TeX 文件。原分节文件可从 Git 历史追溯。
- chapters/ch02.tex：第 2 章 §2.1—§2.10 已合并为唯一正文TeX，15道挑战题与§2.9均已接入并保留原Git SHA。
- figures/ch01-diagrams.tex：可编辑 TikZ 重绘示意图，尚不能代替全部原版插图；具体差异参见 quality-check.md。
- progress.md：每轮已完成范围和下一轮起点。
- quality-check.md：数学、术语、图像及编译核查状态。

编译使用 latexmk -xelatex main.tex，需要 TeX Live、Noto Serif CJK SC、Noto Sans CJK SC 和 Liberation 字体。
现有仓库 GitHub Actions 可在 books 目录更改后触发 XeLaTeX 构建和 Release PDF 发布。

上传的原版扫描 PDF 不纳入 Git 仓库；本译稿不意味着原著的公开出版授权。

## 2026-10-29｜第2章 §2.9—2.10 独有内容回迁

当前 `chapters/ch02.tex` 已完整接入旁切四边形 §2.9（原 `ch02-s9.tex`）与 PR #4 的 §2.10 挑战题2.1—2.15。旧题面四段及原 §2.9 通过 SHA 可恢复，且 `figures/ch02-diagrams.tex` 已无损接入四组原分支 TikZ 宏。旧 `ch02-s9.tex` 不再独立保存，本次净减1个TeX文件。`qa_verify_figure_merge.py` 核验历史源SHA、题数、图形定义及编译入口。图的逐线复刻、独立数学审查、XeLaTeX及PDF终验仍未完成；PR #5 的第3—11章尚未接入。

## 2026-10-29｜PR #5 第3章紧凑回迁（23+1→1）

已将 PR #5 中第 3 章的19份原正文片段、4份章节内TikZ定义以及由旧全书入口独立加载的一份菱形十二面体图稿，全部无损纳入唯一 `chapters/ch03.tex`；编译入口 `main.tex` 现按第1—3章顺序加载。历史24个源Git Blob、旧第3章23条输入顺序及原驱动 Git Blob SHA 都由 `qa_figure_merge_manifest.json` / `qa_verify_figure_merge.py` 验证。没有增加任何第3章散文件；原章有 §3.1—§3.8（含挑战题），数学/几何图并未完成原著逐页终验。PR #5 的第4—11章、题解、索引与其他出版素材依然待独立迁移。

## 2026-10-29｜PR #5 第4、5章原始TeX紧凑回迁

已将 PR #5 的第4章4份原编译分片（2份可编辑TikZ、2份数学正文）无损合入 `chapters/ch04.tex`，第5章5份分片（4份正文、1份TikZ）无损合入 `chapters/ch05.tex`。主入口依次编译第1—5章。第五章调用的梯形图形宏在前一章原源中定义，未丢失跨章依赖。旧分片9个Git Blob SHA和旧驱动两个 SHA 继续由 `qa_figure_merge_manifest.json` / `qa_verify_figure_merge.py` 检查。PR #5 第6—11章与习题解答、参考文献、索引及授权仍待另批迁移；此结构核验不代表原著图逐线或XeLaTeX/PDF出版验收。

## 2026-10-29｜PR #5 第6、7章紧凑入主稿

第6章源驱动的3个章分片合订为 `chapters/ch06.tex`；第7章的5个章与挑战题图分片合订为 `chapters/ch07.tex`。两章首个正文片段仍各引用旧分支单独定义的 TikZ 图形，故原样添加 `figures/ch06-diagrams-round11.tex` 与 `figures/ch07-diagrams-round11.tex`，不删改正文嵌套 `\\input`。相对旧PR 10个活跃TeX源文件，进入主分支的仅4个；历史8个分片、两份依赖图形和两个旧driver Git SHA均在现有QA清单中可验证，编译入口现至第7章。第8—11章、书末题解及PDF数学/图形终校仍待后续。

## 2026-10-29｜PR #5 第8—11章历史源紧凑回迁

已将旧PR #5的第8章5份、第9章5份、第10章4份、第11章6份活跃TeX分片（共20份，包含正文与TikZ图稿）按旧driver调用顺序无损合订到 `chapters/ch08.tex` 至 `chapters/ch11.tex` 四份文件，并从 `main.tex` 顺序加载第1—11章。保留全部20个原Git Blob SHA、4个旧driver SHA和BEGIN/END原始片段；现有 `qa_figure_merge_manifest.json` 与 `qa_verify_figure_merge.py` 添加逐段精确还原、节数/标签/TikZ宏依赖检查。第8、9、10、11章分别7、7、6、5节。此为历史翻译稿结构迁移，不等于定理证明、原图与实际编译的出版级验收；PR #5书后解答、索引、参考文献、版权说明及附录尚待独立整理。

## 2026-10-29｜书末附录、许可、文献与索引的无损迁移

沿原PR #5入口顺序，将完整术语表、图片署名与许可说明、原始印刷页码索引、参考文献与封底译介接入主稿。原文献3个TeX分片已无损合入一个 `chapters/bibliography.tex`，原索引4个分片已无损合入一个 `chapters/index.tex`；原7份分片的Git Blob SHA和两个旧driver的SHA保存在现有清单。术语表、许可说明和封底译介保留旧PR文件原字节及Git SHA，主入口显式引入 `url,xurl` 供许可网址使用。索引页码仍为原书印刷页码，不是中文译本最终页码；实际出版前须重新制索引。挑战题书后解答仍处待迁移状态，不得将当前稿称为全书完成或PDF验收通过。

## 2026-10-29｜PR #5 书后挑战题参考解答压缩

旧 PR #5 `chapters/solutions.tex` 的27份活跃 `\\input` 分片已无损合订为单独 `chapters/solutions.tex`（包括15份TikZ定义和12份解答正文），从第11章后按原书顺序正式接入主稿。第9章参考解答内部仍唯一引用原图稿 `figures/solutions-s9-figures-round29.tex`，该源必须独立保留且原Git Blob SHA不变。27份旧片段、原27输入driver SHA及额外图源SHA保存在原校验清单，可逆恢复；现有 `qa_verify_figure_merge.py` 追加图形宏完整性、旧driver字节恢复与额外图形SHA检查。旧 28 份活跃源现仅需要两份主稿文件；真正逐题推导的数学终审、图形原著对照、XeLaTeX/PDF成品及版权许可仍未完成。

## 2026-10-29｜第一章 TikZ 二合一：主分支净减1份文件

原 `figures/ch01-diagrams.tex` 与 `figures/ch01-details.tex` 均仅为可编辑图形宏定义。现将后者**原字节完整封存**进已有 `figures/ch01-diagrams.tex`，删除独立 `ch01-details.tex`，并移除第1章的重复图形 `\\input`。全书仍由 `main.tex` 仅加载一次第一章图形总稿。原两份已跟踪文件SHA（旧主图 `61bc6d1e…` 与旧细节图 `08978330…`），以及细节图内部两轮历史Git源SHA，已写入原QA来源清单和可逆检验；28个宏定义保持原有顺序与代码，无新增数学改写。相比合并前 `main` **真正净减1份TeX文件**。旧 PR #5 的官方 ElegantBook 类/官方构建脚本与当前项目本地仿制类不兼容，不能在未经真实构建核验时直接替换；其 `repage_index.py` 依赖已删的 `index-part*.tex`，也未贸然导入。独立未引用的历史图稿仍需逐图对照，不能假称出版级准确。


## 2026-10-29｜合订版索引试排与出版文字审校工具

- 原著原版索引始终位于 `chapters/index.tex`，保留原书印刷页码的361条 `\\qidx` 及完整历史Git SHA来源。**不能将原书页码当作中文译本页码**。
- 新的只读预审：`python3 tools/repage_index_compact.py`。检查11章+挑战题参考解答+术语表中各索引中文词的**首次字面候选位置**，在 `build/index-preview/index-audit.json` 报告对应原文件及行号、未匹配词和草稿/术语警告。候选词不等于严格的主题索引匹配；复合术语需人工审定。
- 生成**隔离试排副本**：`python3 tools/repage_index_compact.py --prepare`，仅在忽略的 `build/index-preview/` 下创建TeX复制品，给符合保守放置条件的候选术语插入 `\\phantomsection\\label{qidx-zh:...}`，将试排索引的候选条目改为 `\\pageref{...}`；不动版本管理的章节、原索引、main.tex及来源manifest。
- 只有本地依赖满足时才能运行 `python3 tools/repage_index_compact.py --compile`，该模式先生成副本再进行三轮**实际XeLaTeX**编译，试排的 `build/index-preview/main.pdf` 须自行逐页质检。未命中者明确显示“原书页 …”，不伪造译本数字；所有成功锚定的首次字面出现也必须重新校核其主题相关性。
- 已按同样保守的文本筛选规则核对GitHub远端原稿：361条中**238条可找到候选锚点、123条保留原书页码**（静态预检数据，不是实际Python构建/最终PDF结果）。
- 迁入原PR #5的只读正文编辑检查器 `tools/publication_lint.py`（原Git SHA `9e63f5141fde7605add347fbee5db8e22ddf8948`）：运行 `python3 tools/publication_lint.py` 可报告可达TeX中的草稿语言及术语变体到 `qa-publication-lint.json`，发现警告时按原逻辑返回非零状态。这是编辑门禁，**不能替代数学证明、图形忠实、权利或PDF终验**。
- 现有GitHub工作流保留原SHA来源质检，新增生成索引预览报告；出版文字检查为非阻断型报告项，以免在未经逐条改稿前误称“全部出版合格”。原 PR #5 的旧 `tools/repage_index.py` 仍不可直接使用，因为它会覆盖TeX正文并读取已被合订删除的 `index-part*.tex`。

### 已修复：第11章数表合订损坏

全书现有来源清单的108份历史TeX源逐项静态计算Git Blob SHA，发现且仅发现旧 `chapters/ch11-s4.tex`（历史SHA `fbdc8d4c89eafdb84af19e05c110ca6084e6d88a`）在现有总稿中损坏：礼貌数表15与31所在行被错误插入了已删除的 `\\input{chapters/ch11-s4.tex}`，并失去数学模式结束符、两个列分隔及换行。该处**直接用旧PR #5的原文件逐字恢复**，不创造新改写版：正确完整行是 `15&7+8；4+5+6；$1+\\cdots+5$&31&15+16\\\\`。原有 SHA manifest未改，更严格的QA新增数表回归断言及可达输入文件存在性核对；合订工具也新增了试排前的悬空 `\\input` 拦截。

## 公共排版依赖（2026-12-16）

现行 `elegantbook.cls` 已改为指向 [根公共模板](../../../../vendor/shared-book-assets/elegantbook-bc8e21a0.cls) 的相对 Git 符号链接；原类文件 Git Blob SHA `bc8e21a0096b047c03a01810d9091dd4bc7212fa` 保持一致。整理前提交 `4304ad31d5edb2391f929f1f38e5b45ce03f2a1a`。原始官方类、备用类、书稿、图形和历史质检不变（如项目原有）。Windows 检出须支持符号链接，独立分发须解引用；本次仅验证结构及类文件字节一致性，不代表重新编译通过。
