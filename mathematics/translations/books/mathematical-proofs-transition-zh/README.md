# 《数学证明：向高等数学过渡》中文译稿

> **历史答案整理（2026-10-27）**：第1—10章16份未纳入当前主文件的早期奇数题答案保存在 [`archive/early-odd-answers-ch01-10.txt`](archive/early-odd-answers-ch01-10.txt)，包含全部原文、原始路径、Git Blob SHA及字节数；这些早期版本与现行译文不完全相同。**当前使用的 `answers/odd-answers-ch11.tex` 和 `chapters/answers-odd-ch*.tex` 不变**。本整理仅在独立 PR 分支，未合并主分支；具体完整性由 `qa/verify_source_integrity.py` 的专门测试验证。


原著：Gary Chartrand、Albert D. Polimeni、Ping Zhang，*Mathematical Proofs: A Transition to Advanced Mathematics*，第四版，Pearson，2018（ISBN 9780134746753）。

本项目第1、2章历史分片已合并为 `chapters/ch01.tex` 与 `chapters/ch02.tex`，保留原正文与章节内节次，并以 Git 历史追溯旧文件。本项目只保存中文研读翻译及可复编源码，不上传用户提供的622页受版权保护的原书PDF，不表示取得对外发行授权。采用仓库官方 ElegantBook 4.7（2026-05-01）中文适配类文件，A4、XeLaTeX，固定构图的原创 TikZ 矢量封面（见 [封面源码](cover-design.tex)，不依赖外部图片）。构建：`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`，或由 GitHub Actions 编译并在私有 Release/Artifact 中提供PDF。

详见 [进度台账](progress.md)、[质检记录](quality-check.md) 和 [统一术语](terminology.md)。

## 十轮安排

| 轮次 | 目标 | 状态 |
|---|---|---|
| 1 | 第四版前言、第0章「数学交流」、第1章「集合」（1.1—1.95题） | 中文初译录入；终审未完成 |
| 2 | 第2章「逻辑」、第3章「直接证明与逆否证明」 | 中文初译录入；数学与版面终审未完成 |
| 3 | 第4章「进一步讨论直接证明与逆否证明」、第5章「存在性与反证法」、第6章「数学归纳法」 | 中文初译已录入；终审待完成 |
| 4 | 第7章「证明方法回顾」、第8章「证明或否定」、第9章「等价关系」 | 中文初译录入；逐题终审与PDF验收未完成 |
| 5 | 第10章「函数」、第11章「集合的基数」、第12章「数论中的证明」 | 中文初译已录入（224道习题）；严格终审与PDF验收待完成 |
| 6 | 第13章「组合数学中的证明」、第14章「微积分中的证明」 | 中文初译已录入（174道编号习题）；数学终审和PDF验收未完成 |
| 7 | 第15章「群论中的证明」、在线第16章「环论中的证明」、在线第17章「线性代数中的证明」 | 全部中文初译已录入（134题）；数学逐题终审、原版插图及PDF编译未验收 |
| 8 | 在线第18章「实数与复数中的证明」、在线第19章「拓扑学中的证明」 | 中文初译已录入（135道习题）；数学终审、原版插图及PDF编译未通过 |
| 9 | 奇数编号习题答案和提示、补充章有关答案 | 第9轮答案录入已完成：第1—15章及在线第16—19章原书实际提供的奇数题答案/提示共567条已纳入唯一主文件；第10轮参考文献、索引、数学与PDF终审仍待完成 |
| 10 | 参考文献、出处、符号索引、主题索引及统一校勘 | 原著16条参考文献、33条出处记录、80条符号索引及原书主题索引已录入；原索引第487—491页源码合并至 `chapters/back-topic-index.tex`（保留逐页审校标记）；已完成本轮封面定稿式源码替换、术语表去重及可确定的草稿性文字清理；跨页与整书数学/PDF验收仍未完成 |

第16—19章为原书另外提供的在线章节，本次622页PDF包含了相应补充页。轮次是计划而非进度声明；章节和习题必须逐次依据原文核对。
## 排印与术语质量门禁

- 封面使用 [`cover-design.tex`](cover-design.tex) 中固定构图的原创 A4 TikZ 绘图；主文件 [`main.tex`](main.tex) 直接引入它，不依赖封面位图或随机图形。
- [`terminology.md`](terminology.md) 列明主要数学译名及易混概念的区别，并规范原著勘误、附加证明与索引原始页码的表述。
- 逐一扫描现有 `chapters/*.tex` 的正文（剔除 TeX 注释后），修订明确的编辑状态文字；原著填空题及讨论数学草稿的原文仍予保留。
- [`qa/verify_source_integrity.py`](qa/verify_source_integrity.py) 已扩充至23组源码与数学静态检查，并被纳入目标书籍的构建前置步骤。**GitHub Actions 仍未提供成功执行这些测试或 XeLaTeX 的证据，封面渲染、逐页中文排版与完整数学终审尚待验收。**

## TeX 源码结构与质量检查（2026-10-27）

- 正文第 1—19 章统一采用 `chapters/ch01.tex` 至 `chapters/ch19.tex`；第 0 章仍保留原独立文件。原书各章的定理、习题、公式与分节顺序保持原样，按 `% --- 原分节：原文件.tex ---` 注释标明来源。
- 原书奇数题答案中，原来按 a/b（第 18 章按 a/b/c/d）拆分的第 6、7、10、12—19 章已分别合并为 `chapters/answers-odd-chXX.tex`，每个旧分片由 `% --- 原答案文件：... ---` 注释界定。其余已是整章文件的答案不予改动。
- `qa/verify_source_integrity.py` 通过 `original_chapter_segment()` 和 `original_answer_segment()` 恢复原分节进行数学回归，覆盖原文件顺序、TeX 结构、源章节完整性，以及第 16—19 章原书奇数题答案的**精确题号集合**。译文逐题证明正确性仍需独立人工审校。
- 原始 TeX 文件的独立版本保存在 Git 历史中；本轮未改动书末参考文献、符号索引、主题索引及独立图形。
- 本轮进行了文件与源码级核对，但 GitHub Actions 仍未提供 XeLaTeX 成功执行记录，不能将此视为正式 PDF 编译验收。


## 2026-10-28 当前答案及书末源码合订（PR #51 后续）
- 当前采用的奇数题答案：第1—10章10份、第12—15章4份、第16—19章4份，合订为 `chapters/answers-odd-01-10.tex`、`chapters/answers-odd-12-15.tex`、`chapters/answers-odd-16-19.tex` 三份；第11章 `answers/odd-answers-ch11.tex` 仍保持独立，以维持历史特殊入口及顺序。**18→3，净减15个TeX**。
- 原书参考文献、出处与致谢、符号索引、主题索引四份整合为 `chapters/backmatter.tex`，仍依原书顺序排入。**4→1，净减3个TeX**。
- 每一原版文件内容未作编辑；合订文件中原文件边界均标注 `BEGIN/END ORIGINAL` + 历史Git Blob SHA；`qa/source-consolidation-manifest.json` 保存路径和原始字节数，并通过 `qa/verify_compacted_edition.py` 进行内容校验。
- 和前置的旧答案归档 PR #51 合计：原书工程 **62→28份TeX（净减少34份）**。检查代码会改为从合订源中取回旧答案子稿与索引分页以继续验证数学与术语；勿误把静态校验或文本等价当作XeLaTeX、出版审校通过。


## 2026-10-29：第12—19章奇数题答案再次无损归并

- 将现有 `chapters/answers-odd-12-15.tex` 与 `chapters/answers-odd-16-19.tex` 的8个历史源码段，按原章序无损合为 `chapters/answers-odd-12-19.tex`。每个原始 Git Blob 的路径、SHA 与 UTF-8 字节长度保留；第11章 `answers/odd-answers-ch11.tex` 仍独立，未打乱答案在书中的顺序。
- `qa/source-consolidation-manifest.json` 和 `qa/verify_compacted_edition.py` 已同步更新；`qa/verify_source_integrity.py` 将第12—19章映射到新的合订稿。构建工作流先运行源码归并SHA检查，再运行原有数学与源文件回归。
- 本书 TeX **28→27份**，主文件直接 `\\input` **27→26处**；全仓 **583→582份**。预期归档检查仍覆盖22个历史源片段，原题、证明、符号与书末内容不做删节。
- 本轮仅做源码结构整理；完整Python回归、XeLaTeX编译、PDF排版和译文数学终审仍须以真实运行及人工验收结果为准。
