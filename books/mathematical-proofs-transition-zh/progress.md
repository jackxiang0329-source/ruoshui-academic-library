# 十轮翻译进度：第2/10轮进行中

- 书名：《数学证明：向高等数学过渡》，*Mathematical Proofs: A Transition to Advanced Mathematics*，2018年第四版。
- 源文件：用户上传的622页PDF；本项目编号 `mathematical-proofs-transition-zh`；主分支 `main`。
- **已经录入中文初译**：第四版前言（PDF物理第10—16页，原书ix—xv页），第0章0.1—0.7（物理第18—30页，原书1—13页）；第1章1.1—1.6及补充习题（物理第31—54页，原书14—37页），习题1.1—1.95。
- 章节源码：`chapters/preface-zh.tex`、`chapters/ch00-communicating-mathematics.tex`、`chapters/ch01-sets-a.tex`、`chapters/ch01-sets-b.tex`、`chapters/ch01-sets-c.tex`。
- 格式：GitHub `templates/elegantbook` 官方ElegantBook 4.7中文适配版；A4/XeLaTeX；独立种子 37610942 的 TikZ 封面。
- **未完成**：全部已录入内容的逐式数学终审、习题逐题比对原书PDF页图、插图精确复绘、三轮XeLaTeX编译及最终A4逐页校核。远端Actions以实际运行状态为准，不能把源码上传视为PDF验收。
- **本轮已经录入**：第2章「逻辑」2.1—2.11全部11节（原书38—80页，PDF物理55—97页），习题2.1—2.107；拆分为四个章节TeX文件。
- **本轮下一断点**：第3章「直接证明与逆否证明」原书81页、源PDF物理98页。
- 后续第2—19章、奇数题答案及书末资料，按[README.md](README.md)中的10轮表推进；不得将未译章节记为已译。
- 原书PDF、编译PDF/ZIP不存入Git仓库，只提交可复编源码与审校记录。
## 本轮阶段核验

- 第2章正文、例题与习题初译已录入；不等于出版级数学审校完成。
- 原书例2.1的点 $(1,-1)$ 不属于其指定的 $S\times T$，已在中文版采用论域内的错误代入示例 $(0,-1)$；该校勘在本书质检台账中登记。
