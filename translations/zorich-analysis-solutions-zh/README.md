# 卓里奇《数学分析》两卷习题详解

依 Vladimir A. Zorich, *Mathematical Analysis*, Springer 英文第 2 版整理的中文 LaTeX 习题解答。原书：[第一卷](https://doi.org/10.1007/978-3-662-48792-1) · [第二卷](https://doi.org/10.1007/978-3-662-48993-2)。

## 阅读与编辑入口

| 卷 | 编译主文件 | 可编辑题解 | 习题 |
| --- | --- | --- | ---: |
| I | [main.tex](main.tex) | [zorich_solutions.tex](zorich_solutions.tex) | 346 |
| II | [main-ii.tex](main-ii.tex) | [zorich_solutions_ii.tex](zorich_solutions_ii.tex) | 413 |

两卷合计 **759 道**（原书编号 **729 道**，编者补充 **30 道**），分属 **95 个题组**。两卷共用 [frontmatter.tex](frontmatter.tex) 的书前说明、目录及第一卷符号速查，不再维护第二份书前页。共用 ElegantBook 模板为仓库级 [templates/elegantbook](../../templates/elegantbook/)；本项目无需复制模板类文件。

## 目录与质检

- [当前进度](progress.md)：简短状态、近期里程碑与待办。早期完整流水账仍可在该文件的 Git 历史中查阅。
- [数学质检记录](quality-check.md)：保留逐轮数学修订、反例与严谨性证据。
- [逐题质检台账](qa/exercise-review-ledger.csv)：759 道题的独立验收状态与单题备注。
- [自动结构质检](qa/check_exercise_ledger.py)：核对题号、章节、TeX 公式标记、CSV 一致性与未解决问题标记；GitHub Actions 自动调用。

当前 **759 道仍全部标记为“待独立终验”**，结构检查不能代替独立数学证明。第二卷 **§10.7.1 第 8(c)** 一般不完备空间且 $k>1$ 的情况仍缺完整证明或反例。

## 编译

在本目录使用 XeLaTeX（需 CTeX 中文字体、ElegantBook 相关 TeX 套件）：

```sh
TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}:" \
  latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error main.tex main-ii.tex
```

第二卷入口为 main-ii.tex；它调用共用 main.tex 的排版定义，并加载第二卷题解与专属书前说明。最新内容仍需重新编译并逐页质检。

## 迁移与出版边界

原译解历史 blob SHA 为 `a7d58b81cd6e6bc8b0724acffa9f0c55a3dbbad9`。两卷原教材 PDF 和历史译解 PDF 未迁入，完整逐问对照、出版验收和外部传播授权尚未完成；保留项目根部 .migration-pending 作为迁移验收限制，**不因目录精简而视为可出版**。

## 另著《数学分析与自然科学问题》（2011）

独立附册：[2011 年原著 §2.7 的 10 道正式课后习题解答及 218 道编者原创拓展（合计 228 道）](natural-sciences-2011/README.md)，含 [原题 TeX 解答](natural-sciences-2011/solutions.tex)、[A–L 原创专题](natural-sciences-2011/README.md)、[独立 ElegantBook 主文件](natural-sciences-2011/main.tex)、[原创 218 道逐题进度台账](natural-sciences-2011/qa/extension-ledger.csv) 与 [质检记录](natural-sciences-2011/quality-check.md)。这本书不是原《Mathematical Analysis》第一、二卷，不纳入现有 759 道习题及其 95 个题组、CSV 质检台账。原书第 5 题已标出量纲错误。
