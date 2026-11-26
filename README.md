# 线性代数习题集：中高难度1000例

质检修订版，20 章，每章 50 题。**200 个题族各有 4 道参数与变式题，另有 200 道补充题。** 保留原 A4 封面、交互目录和章节题框。公众号署名移至前言的版本说明。

- [习题册 PDF](线性代数习题集：中高难度1000例.pdf)
- [提示与要点 PDF](线性代数习题集：提示与要点.pdf) · 400 条，按题号覆盖全书
- [题族与参数表](docs/families.csv) · 参数含义、题号与追加的变式
- [题号索引](docs/exercises.csv) · 题型、难度、前置知识、参考用时及提示条目
- [审读记录与专题参考](docs/review.md)

## 编译与校验

编译需 XeLaTeX、latexmk、xeCJK、Unicode Math、Latin Modern Math、TikZ、tcolorbox、AMS-LaTeX、mathtools、fancyhdr、titlesec 和 multicol。中文优先使用 Noto CJK，缺少时使用 TeX Live 自带的 Fandol。可用带上述宏包和字体的 TeX Live、MacTeX 或 MiKTeX。

~~~sh
make               # 编译两册
make pdf           # 仅编译习题册
make hints         # 仅编译提示册
make check         # 编译并检查两册，需要 Python 3、Poppler 和 PyMuPDF
~~~

生成文件为 build/main.pdf 与 build/hints.pdf。也可在仓库根目录分别对 main.tex、hints.tex 运行 latexmk -xelatex -outdir=build。

## 源码结构

chapters/01.tex 至 chapters/20.tex 是逐章题面。guide/chapters/01.tex 至 guide/chapters/20.tex 是逐章提示及标签，两册共用其中的题型、题族标题和前置知识。preamble.tex 与 bookstyle.tex 保存字体和版式。contents.tex 保存目录的专题分组，页码和跳转由 LaTeX 引用解析。每题的难度及参考用时为编排估计。

## 独立教材：线性代数——挑战性习题（第2版）

- [Fuzhen Zhang 教材中文学习整理稿](books/zhang-challenging-problems.tex)：五章题面及答案集中在一个 ElegantBook 源文件，共 433 组题答（51、91、112、128、51）。非官方授权译本，仅供有权访问原书者私人学习。
- 不改变原有千题册的默认编译目标，不另建教材目录或拆分批次文件。

~~~sh
make zhang-source-check  # 检查题答、交叉引用与环境配对
make zhang              # 需要官方 ElegantBook 类，生成 build/zhang-challenging-problems.pdf
make zhang-check        # 进一步检查 PDF 文本、日志、题答锚点与跳转
~~~

请先安装官方 ElegantBook 模板及中文 XeLaTeX 依赖；可用 `kpsewhich elegantbook.cls` 确认模板。PDF 检查还需要 Poppler 与支持 `Document.resolve_names()` 的 PyMuPDF。源码结构检查不替代原文核对、数学审校或全书版面验收。当前真实 ElegantBook 全书编译尚未验收；既有样例编译不可视为全书通过。

### GitHub Actions 自动验收

新增 [Zhang 教材编译与质检](../../actions/workflows/zhang-book.yml) 流程：修改教材、构建入口或质检脚本时触发，也可手动执行。使用官方 ElegantBook v4.7 标签对应提交 `0ff65a821726d945bc425b2ea560aea8227bf6c1`，在构建环境安装类文件，不向教材目录添加第三方模板。先检查源码，再用 XeLaTeX 编译，最后检查 PDF 文本、日志与题答导航。PDF 与日志仅作为私有仓库 Actions 构建产物保留 7 天，不自动发布、不提交中间文件。是否通过以实际运行日志为准；流程配置本身不代表已经编译成功。

首次自动构建（[运行 #1](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/actions/runs/45728195731)）已失败：无步骤日志、无构建产物，故原因尚未确认，不能认定全书编译通过。2026-11-26 本轮另在单一教材源码中补强第一章16道现有解析；未重新取得英文原件，不计为新增翻译。


## 复旦高等代数系列（第四版及习题集）

三份资料均采用官方 ElegantBook 类（中文 XeLaTeX），统一放在 `books/`；每份资料仅维护一个主 TeX 文件，不另设批次目录，不提交扫描原件、临时编译文件或重复模板。保留原作者、原编号和印刷页码；扫描教材为阶段性学习整理稿，不是完整逐字转录。

| 资料 | 当前录入范围 | 下次衔接 |
| --- | --- | --- |
| [复旦大学高等代数习题集](books/fudan-advanced-algebra-problems.tex) | §1.1–1.13，累计201道按原编号整理的学习笔记及独立解析（本轮2020S01–2020S18）；PDF第7–98页 | §1.14，PDF第99页 |
| [高等代数（第四版）学习指导书](books/fudan-advanced-algebra-guide.tex) | 印刷第1–95页及第96页例2.66，第一章50例及45道训练题，第二章至§2.10例2.66，累计116例（单选题干整理，未逐项转录干扰选项） | 印刷第96页（PDF第106页），例2.67 |
| [高等代数学（第四版）](books/fudan-advanced-algebra-textbook.tex) | 印刷第1–109页，第一章学习整理完成，第二章§2.1–2.7及18道例题、57道习题，累计120道课后与复习题；历史与展望为摘要，例1.7.1及习题2.6第1题扫描细节待复核 | 印刷第110页（PDF第126页），历史与展望、复习题二 |

编译示例（需安装官方 ElegantBook 类及中文 XeLaTeX 依赖；不改变原有 Makefile 默认目标）：

~~~sh
latexmk -xelatex -halt-on-error -file-line-error -outdir=build books/fudan-advanced-algebra-problems.tex
latexmk -xelatex -halt-on-error -file-line-error -outdir=build books/fudan-advanced-algebra-guide.tex
latexmk -xelatex -halt-on-error -file-line-error -outdir=build books/fudan-advanced-algebra-textbook.tex
~~~

2026-11-26：已从 main 回读三份源码，确认环境配对、花括号平衡、201组题答编号唯一且一致、116个指导书例题编号（第一章50、第二章66）及三组各15道训练题、教材习题2.2–2.7共57题与18个例题编号。真实 ElegantBook 编译与PDF版面验收尚未执行，源码静态检查不等于编译通过。原件参考链接及书内例题、论文索引按原件保留，未在线核对；习题解析为独立推导。2015A05原提示稳定指数按题设从0开始的定义勘误为2和1；2016S20的Frobenius范数断言补注n=1例外；指导书例1.38零参数时明确两列线性相关；本轮教材例1.5.4及习题1.5第1题的三个非平凡数值行列式以整数递归展开复算。本轮教材Laplace定理的数值子式以整数递归展开复算；例1.7.1原扫描第5行第2列符号不确定，以参数b保留并给出b=3与b=-3两种结果，未声称原件有误。第七轮核对指导书原书印刷第50–53页答案，修正上一轮填空第9题的B列序及答案a+b；教材第一章历史部分为原书摘要，不是逐字转录或独立史学考证。第八轮补正2017A04原提示中二阶幂零块交换矩阵的标量项，指导书例2.12补充零参数和低次幂边界；教材新增7组矩阵乘积结果独立复算。第九轮核对习题集2018S01所引教材例2.5.2（印刷第91页），补足多项式整环中的符号论证；2018S06原提示末式迹符号按题意修正；教材习题2.3两组数值逆阵的双侧乘积及方程组代入已独立复算。第十轮明确2018A09有限极大无关组与极大无关族的区别、2018A13原提示末式导数因子笔误；指导书例2.33补全可逆条件，例2.34的循环矩阵逆阵公式对1至8阶作整数双侧乘积验证；教材习题2.4的8个矩阵用消元复算主元数及阶梯形。第十一轮补注2019S07一阶情形及2019S11加权内积收敛条件，2019S15采用凸包最近点独立证明；教材例2.5.2明确多项式整性论证，四组数值逆阵双侧乘积、三个矩阵方程代入及指导书例2.41的反求伴随阵结果均经精确整数运算核对。本轮保留原编号和内容摘要，部分数值习题以原编号引用原题，未逐字转录全部题面。第十二轮：2019A01保留无分母多项式表达，2019A10用线性同构统一构造三个空间的基，2019A11用行列式系数比较独立证明；指导书例2.57补齐零分母角度及一阶情形、增加迹宏定义；教材分块乘积按扫描读法精确复算，习题2.6第1题的负号及分块边界待高清原件复核，保留参数化计算与所采用读法。真实XeLaTeX编译仍未执行。第十三轮：2020S07按二次极小多项式完整分类不变因子，2020S10用实初等因子统一构造交换子空间，2020S13以二阶Gram矩阵分类惯性指数，2020S17最小平方误差独立推导并复算为0.008780233238730395，与原件一致；指导书及教材Cauchy–Binet专题补充尺寸、奇异情形、等号条件与复数推广。前轮扫描符号仍待高清原件复核。本轮新增36组题例笔记与独立推导；仅完成静态结构检查，尚未执行真实XeLaTeX编译。后续在原有三个文件内追加，不新增章节或批次文件。仅供有权访问原件者私人学习。

## 丘维声《高等代数学习指导书》（上、下册）

- [ElegantBook 中文学习整理稿](books/qiu-advanced-algebra-guide.tex)：原编著丘维声，清华大学出版社，上册2005年、下册2009年。与复旦第四版指导书是不同教材，单独维护一个 TeX 主文件，沿用 `books/`，不新增子目录、批次文件、扫描件或模板副本。
- 第一至四批（2026-11-26）：上册印刷第4–87页（扫描PDF第31–114页），第一、二章及第三章§3.1知识要点，累计52道例题、59个课后大题、19道补充题，共130组题答。第四批新增补充题二16道、§3.1例题7道及习题7个大题，共30组；下一批从§3.2线性相关与线性无关的向量组（印刷第87页/PDF第114页）继续。
- 已核对扫描页并对数值方程组、行列式、排列逆序数作独立精确复算，回读源码检查环境配对、花括号与题数。真实 ElegantBook 全书编译及PDF版面验收未执行；当前仅为阶段性学习整理稿，不是逐字转录或完整全书。

~~~sh
latexmk -xelatex -halt-on-error -file-line-error -outdir=build books/qiu-advanced-algebra-guide.tex
~~~
