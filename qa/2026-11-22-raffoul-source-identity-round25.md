# 第25轮优先级P0：Raffoul《Difference Equations and Applications》原书身份与PDF物理页码来源核验

日期：2026-11-22。此文是**出版社独立书目核验及现有GitHub译稿页码的差异分析**。不是英文原文逐页数学比对，不是认定译文必然出自别书，更不是“原著印刷错误”的结论。

## 1. 正式出版社身份与页码——已核实的Q0事实

- Elsevier/Academic Press, Youssef N. Raffoul, *Difference Equations and Applications*, **ISBN 978-0-443-31492-6**，第1版。出版社书目“1st Edition”日期2024-10-24，另一个产品日期显示2024-12-12；[ScienceDirect官方目录](https://www.sciencedirect.com/book/monograph/9780443314926/difference-equations-and-applications)标Published 2024与**copyright © 2025**。所以仓库标“2025”有可能是版权年口径，不能仅凭出版日期推断错误。
- [Elsevier官方教师检视书目](https://www.inspectioncopy.elsevier.com/book/details/9780443314926)明确列出本书**Page Count: 338**。
- [ScienceDirect同ISBN原书目录](https://www.sciencedirect.com/book/monograph/9780443314926/difference-equations-and-applications)明列**Chapter 1: pp.1–25; Chapter 3: pp.83–136; Chapter 4: pp.137–164; Chapter 5: pp.165–233; Chapter 6 “Lyapunov functions”: pp.235–284; Appendix A: pp.309–317; Bibliography: pp.319–320; Index: pp.321–324**。Chapter 7为“New variation of parameters”，位置在Chapter 6与Appendix A之间；未直接验证其精确起止页，不编造。
- 上述**印刷书页码**与“PDF物理页序号”是两套定义；不能把二者直接做逐页等号。Google Books有不同电子版记录，一处显示290页而出版社版338页，进一步提醒必须以ISBN、版式和**具体源PDF文件**确证映射。

## 2. 与当前仓库“原PDF物理页”标签的真实差异

| 项目 | 同ISBN官方印刷页码 | 当前中文GitHub版本写作“原PDF物理页” | 判定 |
|---|---|---|---|
| 第一章 | 1–25 | README记录17–57 | **未建立映射**：仓库物理跨度41页，官方印刷正文25页 |
| 第六章 | 235–284 | chapter-06-part-65a.tex头部写445–453 | **未建立映射**；官方总书338页，声称的物理第445页已超其印刷总页数 |
| 第七章 | 第六章之后、Appendix A的309页之前 | chapter-07-part-723.tex头部写495–505 | **未建立映射** |
| 全书末尾 | Index pp.321–324，出版社整书338页 | README称“原PDF物理第544页书末索引录完” | **高优先级未解决差异** |

这说明现有稿件把数字当作“已核验对应的原PDF物理页”的用法存在重大**出处可追溯性风险**。标准PDF扫描可以含额外封面、空白页、双页拆分、附加资料，不能由338与544直接下结论“原书必假”或“数学内容全部错误”；但如果没有**原始文件、物理页计数、封面ISBN、版权页与逐章页码对照表**，任何精确页码的源文Q1断言都不可独立复核。

额外风险：README多处历史表述“已经阅读原PDF至第544物理页”与质量报告“没有完成全书原英文数学Q1验收”并列，容易把**来源曾经自述已读**错当作**当前可审计的一手证据**。本轮不会改动历史数学公式/练习，但将这些原书页码标签全数标为**legacy_unmapped**，直到找到真实的同版原文件并逐页建表。

## 3. 本轮强制的来源检查标准（不破坏已写数学稿）

**源文件准入必须同时具有：**
1. 文件实际可读取，并记录文件名、SHA-256、总PDF物理页数；不可仅使用搜索结果摘要、文件名或作者名。
2. PDF扉页与版权页实际截图核对书名、Youssef N. Raffoul、Academic Press/Elsevier、ISBN 9780443314926、版次、出版与版权年；如果不符，独立存放且不当作本书Q1。
3. 依次确认官方原书Chap.1 pp.1–25、Chap.6 pp.235–284、Appendix A pp.309–317和Index pp.321–324在此PDF的**真实物理页码范围**，建立“官方印刷页→PDF物理页→GitHub TeX章节→可信页图”一一对应表。
4. 只有核验过对应原页的公式、例题或图形才可追加**已核实Q1**；历次标为“原作者原印错误”的条目若缺同版源页，改列**source-attribution-pending**，其独立数学论证仍可保留为Q2。
5. 全量LaTeX、严格数学unittest、图表复核等继续维护，但不得将**代码/推导正确**等同于**英文原书翻译一致**。历史记录的“270道不同编号题”仅是**仓库内去重及追踪材料统计**，并不是270道已完成独立同版英文源页核验。

## 4. QA结论及跨书风险

- **Q0官方书目身份：已验证**；**原文件为该官方ISBN/版式且其PDF物理页序号已映射：未验证**；**本轮新增真实Q1源英文数学原页：0页**。
- Raffoul当前数学论证与中文TeX保留，继续作独立Q2；原出版版“作者印错”归属需等Q1。
- Kelley—Peterson第二版有独立同版原件阻塞（Q1数学原页0/Q2原题0/Q3原图0），不能从Raffoul目录或其它同作者书籍补源；来源真伪闸门应分别运行。

**高优先级下一步：** 获取原始两本PDF/DjVu可读文件并首先核扉页、版权页、总物理页和章节定位；此前不凭“已到第544页”等历史宣称增加独立Q1通过页数。
