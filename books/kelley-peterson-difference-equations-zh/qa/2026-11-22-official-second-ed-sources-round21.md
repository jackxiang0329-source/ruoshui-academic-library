# Kelley—Peterson《Difference Equations: An Introduction with Applications》第二版：作者、出版社权威来源核验清单

质检轮次：2026-11-22 第21轮。这里是**同一第二版的书目及源页定位**，不是数学正文翻译，更不能把作者网页列出的链接误认为已打开或验证其PDF内容。

## 1. 已明确验证的三个不同来源

### A. 出版社Elsevier / Academic Press

- 直接来源：[Elsevier: Difference Equations, 2nd Edition](https://shop.elsevier.com/books/difference-equations/kelley/978-0-08-050425-4)（2026-11-22公开页面读取）。
- 标题：*Difference Equations: An Introduction with Applications*；两位作者Walter G. Kelley与Allan C. Peterson；明确标“2nd Edition”。
- 本版重要内容类别：有限差分、线性差分方程、稳定性、渐近方法、自伴二阶线性方程、Sturm–Liouville问题、离散变分、非线性边值问题、偏差分方程。
- 同一出版社在线显示出版日期**2000-06-16**；作者网站和2001年实体书目常写**2001**。这是出版/印次书目显示不同，并不能据此判断为不同的数学内容版次；最后应以用户真正同版原件的扉页和版权页为准。

### B. 本书合作者Allan C. Peterson的大学主页

- 直接来源：[University of Nebraska–Lincoln, Allan C. Peterson](https://www.math.unl.edu/~apeterson1/) 的“Text Books by Allan Peterson”索引（2026-11-22搜索索引可见；本站原HTML直接打开曾发生超时）。
- 作者明确将**2001年第二版**与1991年第一版分开列出，并标记第二版有三个独立资源入口：**Errata**（勘误表）、**important Correction**（重要更正）、**Additional Exercises and Answers**（补充练习与答案）。
- **严格证据状态：** 已确认这些链接在作者索引中被明确列出；但尚未成功取得三份链接所指文件的实际内容、文件路径和原始页号，故不能编造作者勘误条目、数学定理或公式，也不能把它们计成已审数学题数。这三份一手材料的直接读取是下一轮最高优先级之一。
- 作者同站有[第二版样章与目录介绍](https://www.math.unl.edu/~apeterson1/sample_kp.html)，搜索索引明确标“SECOND EDITION”并标示包括目录、前言、Chapter 1和Bibliography的样稿入口。**尚未取得可逐页查看的样章PDF**，不能将目录关键词直接变成真实第一章的Q1核对页数。

### C. 标准书目索引

- [Google Books第二版记录](https://books.google.com/books?id=D7cF_pn7NhoC) 显示学术出版社2001年、403页、ISBN-10 `012403330X`，ISBN-13 `9780124033306`。
- [Open Library第二版记录](https://openlibrary.org/books/OL9282356M/Difference_Equations) 也将实体第二版和ISBN `9780124033306` 对应，页数403。
- **注意**：作者、书名、出版社、ISBN和相应目录关键词可作书目交叉验证；不能凭书目页数去臆测PDF物理页号或公式标号。

## 2. 与GitHub本书骨架的直接对照结论

当前正式主稿 `books/kelley-peterson-difference-equations-zh/main.tex` 明写英文书名、两位作者和“第二版”，与上述官方书目一致，**无需修改未打开的正文**。模板尚未接入原书第一章任何一个 `input{chapters/...}`；无可读同版原PDF时，继续保留零原数学页的质量边界是正确的。

- Q0书目身份：第二版/作者/出版社/ISBN等交叉核验**已完成**；
- Q0外部原作者勘误入口发现：**3类**（errata / important correction / exercises-and-answers），但具体文件内容**尚未读取**；
- Q1可靠可读第二版原正文逐页：**0页**；
- Q2已回源验证的原数学题：**0题**；
- Q3可核验原图：**0图**；
- 已有15个Python模板测试方法定义只属于工程结构，不能转化为Q2；
- 完整XeLaTeX/原书PDF译文与真实CI成功记录未取得，Q1—Q6出版级终验仍不通过。

## 3. 下一步可检验操作，禁止跳步

1. 从作者官方主页**实际打开**对应第二版勘误、重要更正和附加练习PDF/HTML；核对URL、年份、章节与具体页码，再对照书原页，记录“作者给出更正≠现有中文稿发现对应错误”。
2. 若可读取作者第二版样章实际PDF，先截图或渲染确认扉页版次/目录/第一章公式，再逐题Q1/Q2验证；仅凭搜索片段不能计Q1源页。
3. 恢复用户此前提过的同版DjVu原件解码或取得同版可读PDF（出版社、大学作者合法发布的节选可以用于其限定页的校勘，不能假设具有整书授权）。
4. 不将其它版次、同名不同书或Raffoul译稿内容冒作第二版本书。

该清单是第21轮发现的**实际新增来源核验**，不是“第二本译稿已开始数学逐题审校”的假成绩。
