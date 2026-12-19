# 巴黎高师数学讲义精编

本项目为独立中文导读及获授权讲义译读系列，非 ENS 官方出版物。[ENS 课程讲义索引](https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/)用于定位来源，不作为授权证明；作者、具体版本及许可逐卷核实。

## 逻辑卷 · 已实编的阶段稿

## 最新译编进度（2026-12-20）

本轮已推进 Rideau-Kikuchi《Logique》原稿第六章所选内容（原稿第 50–55 页，覆盖原稿 §6.1–6.9）：NBG 的类与集合、谓词式类存在、基本集合公理、分离与 Russell 悖论、Kuratowski 有序对、笛卡尔积、函数与索引族；新增前置说明、类存在定理证明细节及原创习题 31–32 解析。订正了幂类定义与替换公理中的两个原稿指标笔误，并说明原稿暂不含选择公理和基础公理的范围。

源码提交 `b0a00d4`；GitHub Actions [50529165220](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50529165220) 四文档 ElegantBook/XeLaTeX 构建及 PDF 发布成功。逻辑卷 PDF 为 44 页 A4；该卷译稿构建日志无 Overfull/Underfull、缺字或未定义控制序列。PDF 发布提交 `5250f96` 已推送 main。原著许可为 CC BY-SA 4.0，署名与改动说明保留。译编只覆盖原稿选段，证明尚待独立数学终审，不代表整卷全文完成。


- [中文审校 PDF](logic-translation.pdf) · [ElegantBook 源码](logic-translation.tex)
- 原著：Silvain Rideau-Kikuchi, [*Logique*](https://www.math.ens.psl.eu/~rideau/teaching/logic/logique.pdf)，2024-12-11，55 页。源码现覆盖原稿第 1–55 页中的第 1.1、1.2、2.1、2.2、3.1–3.47、4.1–4.2、5.1–5.3、6.1–6.9 节，包含备注 2.12。第 3 章译编初等等价、结构嵌入、初等嵌入、子结构及 Tarski–Vaught 判据。
- 原著首页明确标注 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。本中文译编同许可发布，保留署名、来源、版本及改动说明。译文与原创补证、习题、勘误分开标识；未经原作者审定。
- 勘误或澄清：布尔子代数的补封闭，主滤子的非零条件，布尔环理想的吸收条件，命题真值函数的交并次序，紧致性论证中否定的前提范围，以及约束变量换名的无捕获条件。
- 新增材料包括 Stone 对偶的逆像方向、自由布尔代数的有限极小项证明，以及六道原创习题和解析。本次继续译入原稿 2.2 节，并添加三个明确标为原创的习题及解析。译编补证覆盖商关系的传递性、函数与关系解释的良定义、Łoś 定理按公式构造归纳，及紧致性证明中滤子基的有限交性质。存在量词见证和超滤子扩张所需选择原则另行标明。
- 本文件是授权原稿的译编版发行说明。仓库原有的 `logic.tex` 是并行维护的原创导读，不由本次提交替换。
- 原稿 SHA-256：`c2645f793f276acc9ccc8107995461e8feea7fdb24610b0b3ba1055c3c13a8b1`。

## 本轮新增译编

原稿 2.2 节已收入 `logic-translation.tex`，并纳入 ElegantBook / XeLaTeX 工作流。该段为经 CC BY-SA 4.0 许可的改编译文；新增补证与习题已区分标识，原著作者未审定本译文。

## 抽象代数卷 · 原创导读

[源码](main.tex)：现有 16 章，非 ENS 原稿翻译。Smith 标准形与有限生成模分解的存在性、Artin 固定域定理已补入。分解唯一性、完整伽罗瓦对应、代数几何及习题体系仍待完善。本批未改动代数卷，也未发布该卷 PDF。[代数课程页](https://www.math.ens.psl.eu/formations/algebre-1/)的可访问性不等于翻译再发布授权。

## 编译

从本目录用仓库共享 ElegantBook 4.7 运行 XeLaTeX 两遍。若本目录未放置类文件，可设置 `TEXINPUTS=../../../../vendor/elegantbook/4.7//:` 后编译 `logic-translation.tex`，第二遍生成目录和书签。



### 本轮编译验收

译稿源文件提交 `84ccdf0`；新增译入原稿第 2.2 节后，GitHub Actions 构建 [50504757188](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50504757188) 成功。`pdfinfo` 验证译稿 PDF 为 12 页 A4；译稿自身日志未发现 Overfull/Underfull hbox/vbox、缺字或未定义控制序列。已渲染并目视检查新增页 9–12，正文、公式、目录和页码未见裁切、重叠或越界。三卷并行重编为43、54、29页。其他卷日志仍有封面 Underfull hbox（各一处），抽象代数卷另有两条 PDF 书签数学字符警告；这些不是本次译稿新增警告，留作后续排版清理。PDF 发布提交 `a29c574` 已推送 main。


### 新增译编（待本轮构建验收）

已继续译入原稿第 3.1–3.15 节：理论的完备性、同态与嵌入、量词无关公式判据、初等嵌入、同构初等性、超积对角嵌入、子结构及 Tarski–Vaught 见证判据。对原稿证明补出公式归纳步骤，并添加嵌入反例、非初等子结构及见证判据习题。构建状态以本轮 Actions 结果为准。


### 原稿第 3 章译编验收

源码末次提交 `f4a7dd6`（此前主章提交 `97e1022`）。Actions [50508289168](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50508289168) 的四文档 XeLaTeX 编译、工件上传及 PDF 发布均成功。译稿共16页 A4；译稿日志无 Overfull/Underfull hbox/vbox、缺字或未定义控制序列。新增第13–16页已渲染检查，未见裁切、重叠或越界。三卷页数分别43、54、29；三卷日志仍有封面 Underfull hbox 和抽象代数卷书签数学字符警告。PDF 发布提交 `1cb0892` 已推送 main。本轮证明经过逐步逻辑检查，尚无独立数学终审。


### 本轮译编验收

新增原稿 3.16–3.20：基数预备、向下 Löwenheim–Skolem 定理、可定义集及其在初等嵌入下的唯一延拓，并附两个原创习题解析。源码提交 `7e23c2f`；Actions [50509227975](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50509227975) 四文档 XeLaTeX 编译、工件上传及 PDF 发布成功。译稿 PDF 为18页 A4，末两页已渲染目视检查，正文公式未见裁切或重叠；本卷日志无排版警告、缺字或未定义命令。三卷导读页数为43、54、29页，仍有封面 Underfull 与 hyperref 警告，抽象代数卷另有书签数学字符警告。PDF 发布提交 `1144d07`。注意本轮目视发现自动编号深至 `3.6.0.0.1`，下一轮需统一层级编号格式。新增证明已做逐步逻辑检查，未经过独立数学终审；原稿仍为分阶段译编，非全文译本。

### 本轮续译与复编验收

本轮新增原稿 3.21–3.27：定义集沿初等嵌入的自然延拓、初等/无量词图示与判据、向上 Löwenheim–Skolem 定理及推论、向量空间例子、A. Robinson 联合嵌入定理；补充证明细节和原创习题解析。将 `\paragraph` 标题改为无编号样式，消除 ElegantBook 产生的过深层级编号。源码修订提交 `ac36585`；Actions [50511350845](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50511350845) 四文档构建、工件上传及 PDF 发布成功。译稿 19 页 A4，末两页渲染检查未见裁切、重叠或越界；译稿日志无 Overfull/Underfull、缺字或未定义控制序列。构建控制台仍有一条 `xdvipdfmx` 重复页面对象警告（`@page.1 already defined`），需后续定位。三卷导读页数43、54、29，仍有封面 Underfull 与部分 hyperref 书签警告。PDF 发布提交 `857aa39`。新增数学内容做了逻辑步骤检查，未经过独立数学终审；本译稿仍为分阶段译编，覆盖原稿至第 3.27 节，并非全文译本。


### 量词消去译编验收

本轮新增原稿 3.28–3.39：Keisler–Shelah 定理备注、量词消去定义与公式判据、Stone 空间解释、五种等价刻画及证明、向量空间与稠密无端点线序例子；补充量词消去证明并附原创习题解析。按逻辑修正原稿例 3.39 对稠密序上下界的索引笔误。源码提交 `2408954`；Actions [50517337981](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50517337981) 四文档构建、工件上传及 PDF 发布成功。译稿 22 页 A4；新增第 21–22 页已渲染检查，无裁切或重叠。译稿日志无 Overfull/Underfull、缺字或未定义控制序列；`hypertexnames=false` 后，重复页面对象警告已消失。其他三卷仍有封面 Underfull 警告，抽象代数卷有 PDF 书签数学字符警告。发布提交 `ecabb71`。新增证明做过逐步逻辑检查，未经过独立数学终审；译稿覆盖原稿至第 3.39 节，仍是分阶段译编，不是全文译本。


### 原稿第 3.40–3.47 节译编验收

本轮继续完成原稿第 3.40–3.47 节：代数闭域量词消去、Chevalley 构造性定理、按特征的理论完备性、类型空间与素谱、弱 Hilbert 零点定理、Lefschetz 原理及 Ax 定理；新增证明说明与原稿习题 19–21 解析。针对量词消去证明补明部分嵌入也保量词无关句，确保特征一致，修正空生成子域情形的论证缺口。译稿推进至原稿第 28 页、§3.47，仍为分阶段译编，不是全文译本。

源码提交 `4ff0680`；GitHub Actions [50518329887](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50518329887) 的四文档 ElegantBook/XeLaTeX 构建、工件上传及 PDF 发布均成功。授权译稿 PDF 为 25 页 A4，末两页已渲染目视检查，未见裁切、重叠或越界；该卷最终日志未见 Overfull/Underfull、缺字、未定义控制序列或重复页面对象警告。三份其他导读 PDF 分别为 43、54、29 页；它们仍有封面 Underfull 警告，抽象代数卷另有 PDF 书签数学字符警告。发布提交 `e327009` 已推送 main。新增证明经过逐步逻辑检查，尚未独立数学终审；本项目不以编译通过代替数学终审。


### 原稿第 4.1 节译编验收

本轮新增命题逻辑相继式演算：相继式语义、四条基本规则、可靠性与完备性、派生规则、切消去及其与 Stone 对偶的联系，并附两道原创习题解析。复核时订正了恒假式左规则的文字方向；后续源码和 PDF 均已包含该订正。源码提交 `6c1b8ca`；Actions [50520158806](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50520158806) 四文档 ElegantBook/XeLaTeX 构建、工件上传及发布均成功。译稿 PDF 28 页 A4；新增末三页已渲染目视检查，无裁切、重叠或越界，最终构建日志未报告译稿排版溢出、缺字或未定义控制序列。三份并行导读 PDF 为43、54、29页，其他卷仍有封面 Underfull 警告，抽象代数卷另有书签数学字符警告。PDF 发布提交 `8b10540` 已推送 main。新增证明已逐步逻辑核查，但未经过独立数学终审；译稿仍为分阶段稿，非全文翻译。


### 原稿第 4.2 节译编验收

本轮完成一阶逻辑证明系统至完备性定理：无捕获代入与代入引理、全称量词及等号规则、存在量词派生规则、句法公式代数中的全称下确界、全称完备超滤子、项模型真值引理，以及由 Baire–Čech 定理导出一阶完备性；补充两道原创习题解析。源码提交 `ed13eeb`；Actions [50521984808](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50521984808) 四文档构建与发布成功，译稿 PDF 为32页 A4，末三页已渲染目视检查，无裁切、重叠或越界，译稿构建日志未报告排版溢出、缺字或未定义控制序列。三份其他卷 PDF 分别43、54、29页；它们仍有封面 Underfull 警告，抽象代数卷另有 PDF 书签数学字符警告。PDF 发布提交 `562ee6f` 已推送 main。新增证明已逐步逻辑核查，未经过独立数学终审；项目仍为分阶段译编，非全文翻译。


### 原稿第 5.1–5.3 节续编验收

本轮新增 PA₀ 与 PA、标准初段、Σ₁ 公式、递归函数与可枚举集合译编；续译至第 5.3 节，涵盖哥德尔编码、对角引理、真理不可定义、Church 定理、Gödel/Rosser 第一不完备定理及第二不完备定理证明骨架，并加入四道原创习题解析。原稿第 5.14 节比较函数特征函数的 0/1 次序与其文字定义相反，已标明并按定义更正。

源码提交依次为 `314fdd1`、`58f22f2`、`c50be1d`、`f991c40`、`f17215c`、`e350de6`、`ca07da4`、`7d06dd8`、`77f7e00`、`b29a205`；PDF 发布提交 `5ae9cd6`。GitHub Actions [50527156093](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/50527156093) 四文档 ElegantBook/XeLaTeX 构建、工件上传及 PDF 发布成功。逻辑译编 PDF 为 40 页 A4；末两页已渲染检查，末题题干与解析在同页。该卷日志未见 Overfull/Underfull、缺字或未定义控制序列；其它卷封面仍有 Underfull 警告。译编证明经逐步推理检查但未独立数学终审；第二不完备定理处明确标为证明骨架，译稿仍非全文。
