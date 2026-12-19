# 线性代数与高等代数资料库

每册使用独立目录，main.tex 是当前主源码（仅有 Markdown 的教材暂以分卷原稿为入口）。所有资料以 main 分支当前版本为准。

## 常用入口

- [全部书籍](books/) · 本地 LaTeX 主入口（含阶段性重构稿），跨学科资料见下方链接
- [《线性代数中高难度500例（非数学专业）》](books/linear-algebra-500-nonmajor/README.md) · [当前 PDF](books/linear-algebra-500-nonmajor/linear-algebra-500-current.pdf)
- [千题册 PDF（仓库现存版）](books/linear-algebra-1000/exercises.pdf) · [提示与要点 PDF（仓库现存版）](books/linear-algebra-1000/hints.pdf)
- [题号索引](books/linear-algebra-1000/docs/exercises.csv) · [题族表](books/linear-algebra-1000/docs/families.csv) · [千题册审读记录](books/linear-algebra-1000/docs/review.md)
- [历史录入与审校台账](tools/history.md)（原 README 原样保存；旧路径、断点及编译命令仅供追溯）

## 跨学科书目

以下九套解析几何资料统一由解析几何学科维护：原八套已核对整目录 Git tree SHA，另《大学解析几何综合讲义》的两个 TeX 源文件已逐项核对 blob SHA 完全一致。线性代数不再保留该讲义的独立入口目录或重复 TeX 源码，迁移记录通过固定提交查阅。

- [大学解析几何综合讲义](../analytic-geometry/books/analytic-geometry-notes/main.tex) · [固定迁移记录](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/1a1de802dbe0b37e4bbb8ad600f58be78099e09c/mathematics/linear-algebra/books/analytic-geometry-notes/MIGRATION.md)
- [gao-hongzhu-space-analytic-geometry-3e](../analytic-geometry/books/gao-hongzhu-space-analytic-geometry-3e/main.tex)
- [gao-hongzhu-space-analytic-geometry-solutions-3e](../analytic-geometry/books/gao-hongzhu-space-analytic-geometry-solutions-3e/main.tex)
- [li-yangcheng-space-analytic-geometry-2007](../analytic-geometry/books/li-yangcheng-space-analytic-geometry-2007/main.tex)
- [qiu-weisheng-analytic-geometry-answers](../analytic-geometry/books/qiu-weisheng-analytic-geometry-answers/main.tex)
- [ren-mingming-zhang-shijin-analytic-geometry-guide-4e](../analytic-geometry/books/ren-mingming-zhang-shijin-analytic-geometry-guide-4e/main.tex)
- [shao-sen-li-bing-xiao-yongzhen-space-analytic-geometry-guide](../analytic-geometry/books/shao-sen-li-bing-xiao-yongzhen-space-analytic-geometry-guide/main.tex)
- [xu-yang-yang-xingyun-space-analytic-geometry-applications](../analytic-geometry/books/xu-yang-yang-xingyun-space-analytic-geometry-applications/main.tex)
- [yang-wenmao-space-analytic-geometry-exercises](../analytic-geometry/books/yang-wenmao-space-analytic-geometry-exercises/main.tex)


解析几何逐题复算统一使用[解析几何复算脚本](../analytic-geometry/scripts/verify_math.py)。原线性代数 `scripts/verify_math.py` 与其 Git blob 完全相同（`5c7cb3c4bd40069ddfe814441e4faed0803838cd`），故移除重复副本，历史脚本可从[固定快照](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/1a1de802dbe0b37e4bbb8ad600f58be78099e09c/mathematics/linear-algebra/scripts/verify_math.py)恢复。从仓库根目录执行 `python mathematics/analytic-geometry/scripts/verify_math.py`；旧台账中的原路径仅供追溯。本次未改数学断言或书稿。

## 书目

| 资料 | 目录 | 当前源码 |
| --- | --- | --- |
| 高等代数考研：高频真题分类精解300例 | [advanced-algebra-exam-300](books/advanced-algebra-exam-300/) | [main.tex](books/advanced-algebra-exam-300/main.tex) |
| 高等代数与解析几何补充习题900 | [advanced-algebra-geometry-900](books/advanced-algebra-geometry-900/) | [main.tex](books/advanced-algebra-geometry-900/main.tex) |
| 高等代数方法选讲（曹重光） | [cao-advanced-algebra-methods](books/cao-advanced-algebra-methods/) | [main.tex](books/cao-advanced-algebra-methods/main.tex) |
| 高等代数（第四版）学习指导书 | [fudan-advanced-algebra-guide](books/fudan-advanced-algebra-guide/) | [main.tex](books/fudan-advanced-algebra-guide/main.tex) |
| 复旦大学高等代数习题集 | [fudan-advanced-algebra-problems](books/fudan-advanced-algebra-problems/) | [main.tex](books/fudan-advanced-algebra-problems/main.tex) |
| 高等代数学（第四版） | [fudan-advanced-algebra-textbook](books/fudan-advanced-algebra-textbook/) | [main.tex](books/fudan-advanced-algebra-textbook/main.tex) |
| 高等代数：定理·问题·方法 | [hu-liu-theorems-problems-methods](books/hu-liu-theorems-problems-methods/) | [main.tex](books/hu-liu-theorems-problems-methods/main.tex) |
| 高等代数简明教程（第二版）下册 | [lan-advanced-algebra-lower](books/lan-advanced-algebra-lower/) | [main.tex](books/lan-advanced-algebra-lower/main.tex) |
| 高等代数简明教程（第二版）上册 | [lan-advanced-algebra-upper](books/lan-advanced-algebra-upper/) | [main.tex](books/lan-advanced-algebra-upper/main.tex) |
| 线性代数引论（第二版） | [lan-linear-algebra-introduction](books/lan-linear-algebra-introduction/) | [main.tex](books/lan-linear-algebra-introduction/main.tex) |
| 高等线性代数学（李、白、周） | [li-bai-zhou-advanced-linear-algebra](books/li-bai-zhou-advanced-linear-algebra/) | [main.tex](books/li-bai-zhou-advanced-linear-algebra/main.tex) |
| 线性代数（李炯生、查） | [li-jiongsheng-zha-linear-algebra](books/li-jiongsheng-zha-linear-algebra/) | [main.tex](books/li-jiongsheng-zha-linear-algebra/main.tex) |
| 线性代数（数学专业用，李尚志） | [li-shangzhi-linear-algebra](books/li-shangzhi-linear-algebra/) | [main.tex](books/li-shangzhi-linear-algebra/main.tex)（阶段性重构；原 Markdown 分卷保留） |
| 线性代数学习指导（李尚志） | [li-shangzhi-linear-algebra-guide](books/li-shangzhi-linear-algebra-guide/) | [main.tex](books/li-shangzhi-linear-algebra-guide/main.tex) |
| 高等代数解题方法与技巧 | [li-shizheng-algebra-problem-techniques](books/li-shizheng-algebra-problem-techniques/) | [main.tex](books/li-shizheng-algebra-problem-techniques/main.tex) |
| 高等代数中的典型问题与方法 | [li-zhihui-typical-algebra](books/li-zhihui-typical-algebra/) | [main.tex](books/li-zhihui-typical-algebra/main.tex) |
| 线性代数习题集：中高难度1000例（含提示与要点） | [linear-algebra-1000](books/linear-algebra-1000/) | [main.tex](books/linear-algebra-1000/main.tex) |
| 线性代数六百证明题详解 | [linear-algebra-proof-600](books/linear-algebra-proof-600/) | [main.tex](books/linear-algebra-proof-600/main.tex) |
| 高等代数同步辅导及习题全解 | [ning-bo-advanced-algebra-guide](books/ning-bo-advanced-algebra-guide/) | [main.tex](books/ning-bo-advanced-algebra-guide/main.tex) |
| 线性代数习题集（Proskuryakov） | [proskuryakov-linear-algebra](books/proskuryakov-linear-algebra/) | [main.tex](books/proskuryakov-linear-algebra/main.tex) |
| 线性代数疑难问题选讲 | [pu-linear-algebra-questions](books/pu-linear-algebra-questions/) | [main.tex](books/pu-linear-algebra-questions/main.tex) |
| 高等代数学习指导书（丘维声，上、下册） | [qiu-advanced-algebra-guide](books/qiu-advanced-algebra-guide/) | [main.tex](books/qiu-advanced-algebra-guide/main.tex) |
| 高等代数辅导与习题解答（王萼芳、石生明） | [wang-e-fang-advanced-algebra-guide](books/wang-e-fang-advanced-algebra-guide/) | [main.tex](books/wang-e-fang-advanced-algebra-guide/main.tex) |
| 高等代数（第三版） | [wang-shi-advanced-algebra](books/wang-shi-advanced-algebra/) | [main.tex](books/wang-shi-advanced-algebra/main.tex) |
| 高等代数的常用方法 | [wang-zhou-common-methods](books/wang-zhou-common-methods/) | [main.tex](books/wang-zhou-common-methods/main.tex) |
| 高等代数（北大第三版）导教·导学·导考 | [xu-lu-gaodai-third-edition](books/xu-lu-gaodai-third-edition/) | [main.tex](books/xu-lu-gaodai-third-edition/main.tex) |
| 线性代数与矩阵论（第二版） | [xu-yichao-linear-algebra-matrix-theory](books/xu-yichao-linear-algebra-matrix-theory/) | [main.tex](books/xu-yichao-linear-algebra-matrix-theory/main.tex) |
| 高等代数习题（杨子胥） | [yang-zixu-algebra-exercises](books/yang-zixu-algebra-exercises/) | [main.tex](books/yang-zixu-algebra-exercises/main.tex) |
| 高等线性代数（张贤科） | [zhang-advanced-linear-algebra](books/zhang-advanced-linear-algebra/) | [main.tex](books/zhang-advanced-linear-algebra/main.tex) |
| 线性代数——挑战性习题（第2版） | [zhang-challenging-problems](books/zhang-challenging-problems/) | [main.tex](books/zhang-challenging-problems/main.tex) |
| 高等代数（张贤科） | [zhang-xuke-advanced-algebra](books/zhang-xuke-advanced-algebra/) | [main.tex](books/zhang-xuke-advanced-algebra/main.tex) |
| 高等代数解题方法（张贤科） | [zhang-xuke-algebra-problem-methods](books/zhang-xuke-algebra-problem-methods/) | [main.tex](books/zhang-xuke-algebra-problem-methods/main.tex) |
| 高等代数解题法（赵礼峰） | [zhao-lifeng-algebra-problem-methods](books/zhao-lifeng-algebra-problem-methods/) | [main.tex](books/zhao-lifeng-algebra-problem-methods/main.tex)（27/27节阶段覆盖，待全书终审；[原稿](books/zhao-lifeng-algebra-problem-methods/source.md)保留） |
| 高等代数题解精粹（钱吉林，第2版） | [qian-jilin-algebra-solutions](books/qian-jilin-algebra-solutions/) | [main.tex](books/qian-jilin-algebra-solutions/main.tex)（完整覆盖12/26节；已重构题1—329；[原稿](books/qian-jilin-algebra-solutions/source.md)保留） |
| 考研高等代数辅导——精选名校真题（刘洪星） | [liu-hongxing-algebra-exam-guide](books/liu-hongxing-algebra-exam-guide/) | [main.tex](books/liu-hongxing-algebra-exam-guide/main.tex)（第一、二章87例28练习及第三章例3.1—3.34已重构；[原稿](books/liu-hongxing-algebra-exam-guide/source.md)保留） |
| 高等代数考研教案（北大第四版，第3版，徐仲等） | [xu-zhong-algebra-exam-lesson-plans](books/xu-zhong-algebra-exam-lesson-plans/) | [main.tex](books/xu-zhong-algebra-exam-lesson-plans/main.tex)（第一章1.3.1—1.3.11及第二章2.3.1—2.3.15阶段重构；[原稿](books/xu-zhong-algebra-exam-lesson-plans/source.md)保留） |

## 编译

千题册正文与提示现集中为六个 TeX 文件：`main.tex`、`hints.tex`、`shared.tex`、`contents.tex`、`exercises.tex`、`solutions.tex`。原20章题面和20章提示顺序不变，质检脚本按章节标记检查。

需 XeLaTeX、latexmk、中文字体及所需宏包；共享 ElegantBook 类位于 [templates](templates/)。构建产物统一进入根目录 build/，不提交中间文件。仓库现存 PDF 不代表所有 TeX 已完成最新编译。

```sh
make                       # 千题册与提示册
make check                 # 千题册及提示册原有导航验收
make list                  # 可编译的书籍目录
make audit                 # 全库结构、重点题号和疑难题线索审计
make book BOOK=hu-liu-theorems-problems-methods
make books                 # 尝试编译全部 main.tex，首次错误即停止
make zhang-check           # Zhang 挑战性习题专项验收
```

单册输出为 build/<目录名>/main.pdf；千题册默认两册为 build/main.pdf、build/hints.pdf。

## 自动编译与最新版 PDF

[原统一编译配置](../../docs/migration-audit/workflows/mathematics/linear-algebra/books.yml)已保留于迁移审计，当前不是根工作流。其原设计为按修改范围编译、支持单册或全库运行及独立验收；恢复到根工作流并取得实际运行证据后才视为启用。

成功构建的 PDF、日志和自动检查报告按提交 SHA 保存于 Actions Artifacts（保留14天）；失败的构建产物不可视为定稿。仓库原有千题册 PDF 保留为历史现存版，不自动覆盖。中文文本、缺字、引用、横向及纵向溢出由程序检查；数学内容和人工逐页视觉验收仍须独立完成。

## 全库累计数学质检概况（2026-11-30）

本轮钱吉林《高等代数题解精粹》第2版连续完成第71—96题（26项），第二章第2节实际范围60—96共37题，至此全部覆盖。上一轮仅完成60—70题时将未完节计入5/26且误报下一断点，现已纠偏；原书第二章仅两节，真正下一断点为第三章第1节“概念与解法”、题97起。新增25项按可见题意独立推导且未列待核，题92第三对角元x_2/x_3冲突保留原页核验。本轮补严题71/79相邻行差次序、题75递推漏项、题78一阶边界、题80平凡单位根、题84退化参数、题93符号、题95零参数及题96根和重数。实际独立执行SymPy共516项精确断言，覆盖全部26编号题（含置换穷举、1—7阶精确矩阵、零参数、复单位根及符号恒等式），全部通过；26题代表性公式与中文说明以ctexart实际XeLaTeX双遍生成3页，无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，中文提取321字且无替换字符，3页缩略总览已检查。该样稿不是完整正文或ElegantBook正式全稿编译；本地kpsewhich未找到elegantbook.cls，GitHub仓库模板文件存在，但本地无法直接下载私有仓库源码（网络请求未成功），正式全稿构建仍未验证。本册累计96项，87项独立推导且未列待核，9项待核，第一、二章完整阶段覆盖5/26节（19.23%）。正文提交 [c372672](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c372672f287b537310969222442b30c25d71a299)，措辞复核 [27a0c3b](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/27a0c3b7f59786abdf7777b6a5758ef4c3accf6d)。不重复归档、不新增零散文件，四册原始source.md不变。

上轮历史记录（章节覆盖及断点已由最新记录纠偏）：钱吉林《高等代数题解精粹》第2版完成第2.2节$n$阶行列式的计算方法的题60—70（共11项），均按可见题意独立推导且未列待核。修正题62原稿漏掉的权重$i$，并补充题63退化参数、题64递推初值、题65反序符号、题66重合节点边界；题67、68使用不除以可能为零参数的多重线性证明；题70用Legendre公式确认末尾30个零。题68中间曾发现初拟秩一分解不符合原矩阵结构，已撤销并改用原始列变换及下三角证明；题69将行差操作明确为自上而下的连续变换。修正题62的数值示例（行列式为4而非5），题65仅反转行并严格核对Vandermonde符号。SymPy实际运行82项符号/精确断言全部通过（含各题小阶数符号验证、n=5至8的精确代入、题62反例数值核对及题69连续行变换链专项验证）。本节代表性正文与公式用ctexbook执行XeLaTeX双遍编译2页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，PDF两页已目视检查；不是正式ElegantBook全稿构建。本册累计70项，62项独立推导且未列待核、8项待核，当时完整覆盖4/26节，第2.2节完成11/37题。正文提交 [f13af7c](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f13af7c4a757354dd3f87ce35bfef304e617575e)，题68证明修正提交 [84ef75e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/84ef75e05b6c4bdb1add2d462f0a19c950115121)，题69操作次序修正提交 [166f446](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/166f446b343920c9c7819768f3ffad85e10c9d22)，题62/65最终校正提交 [78d5050](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/78d50501d4b07d38f55c4fbab5babc69e3afb749)，目录断点校正提交 [d4efff7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/d4efff719a91bcd1f5b0a1c282ea62a226c5f846)。该历史记录的下一实际断点为第71题。四册原始source.md不改，无新增零散文件。

本轮钱吉林《高等代数题解精粹》第2版完成第2.1节行列式定义与性质（题47—59，共13项）。新增12项按可见题意独立推导且未列待核，1项待核（题48独立题面缺失、所见恒等式系数冲突）；纠正题50答案D为B（值3），补严题49单位根分解、题53奇异参数、题54递推、题55分块符号、题58齐次Vandermonde零值边界及题59对角缩放。独立SymPy实际运行211项精确断言全部通过（11项具体符号或数值验证、40组各5项矩阵恒等式与齐次行列式精确复算）。题47、48、49、54、55、58、59代表性公式与中文说明用ctexbook实际XeLaTeX双遍生成2页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查；非完整章节或正式ElegantBook全稿编译，当前环境未找到elegantbook.cls。本册累计59项，51项独立推导且未列待核、8项待核，阶段覆盖4/26节（15.38%）。正文提交 [e7ef66e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/e7ef66ee7e308a7bb7dee910bea1d8f06a968762)。下一断点第2.2节行列式的计算方法。原稿不改，无新增零散文件。

本轮钱吉林《高等代数题解精粹》第2版完成第1.3节多元多项式（题40—46，共7项），第1章三节阶段覆盖完成。新增5项按可见题意独立推导且未列待核，2项待原页核验（题42判别式系数、题44三次项识别）；修正题41根式分母并列出全部六个有序根组、题45新方程二次项符号，补严Gauss引理、实不可约式分类、循环行列式及分母定义域。独立SymPy精确复算512项全部通过（初次脚本属性调用错误已改正并重新完整运行）。本节完整正文以ctexbook兼容类实际XeLaTeX双遍编译4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取1255个中文字符、无替换字符，4页缩略总览已核；末页仅质检摘要，正式ElegantBook分页仍须终验。本册累计46项，39项独立推导且未列待核、7项待核，正文3/26节（11.54%）。正文提交 [97c1f04](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/97c1f044ebea2cfe5779183b6cabac3fac54da40)。下一断点第2.1节行列式的定义与性质。四册原稿不改，无新增零散文件；当前环境未安装ElegantBook类，正式全稿编译尚未确认。

本轮钱吉林《高等代数题解精粹》第2版完成第1.2节（题17—39，共23项）；新增19项按可见题意独立推导且未列为待核，4项待核（23导数阶数、31根域、32系数域、37正次数条件）。修正题20错误逆命题、题27 Bézout 系数、题35无有理根不充分的证明，补严重根、互素零边界、Eisenstein 判据及倒数多项式。累计39项中34项独立推导、5项待核，2/26节（7.69%）阶段覆盖。实际执行SymPy 202项精确断言全部通过；第17、20、21、27、31、35、38、39题代表性公式及说明以ctexbook兼容类XeLaTeX双遍生成2页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取214个中文字符、无替换字符，2页均已目视检查；不是正式ElegantBook全稿编译。本轮提交 [fe271ce](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/fe271cece3b7f1baf2265c286b2d5396796e4da1)，正式构建状态未能取得证据（提交关联工作流查询仅支持PR运行，返回空）。下一断点第1.3节多元多项式。四册原稿不改，无新增零散文件。

最新推进：赵礼峰《高等代数解题法》完成第9.2节双线性函数（5例6题，共11项），全书第1至9章目录27/27节（100%）阶段性正文覆盖。累计230例546道编号习题共776项，其中734项按可见题意独立推导且未列为待核，42项待原页核验（新增9.2例5非零条件及反对称投影公式、9.2-1维数和核定义）。补严合同、左右根基、复各向同性向量、反对称标准形、矩阵空间Kronecker积、正定度量正交化及型对偶基。实际独立执行SymPy 364项精确断言全部通过（具体题10、合同及左右根基150、Kronecker积24、正交直和60、交替型与各向同性80、复对偶基40）。部分内容提要及例2、3、5与习题2、3、6代表性正文以ctexbook兼容类XeLaTeX双遍编译生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，4页已检查缩略总览；仅为抽样编译。GitHub Actions第573次运行select任务失败，正式编译跳过。正文提交 [85957f0](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/85957f000044cd7735de66bac7c5f1d6733c334e)，复核提交 [bcd8bc6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/bcd8bc6e00528e9a0d366f6c47c2651fb7999671)。赵礼峰册转入全书终审，保留42项待核、全稿数学一致性检查、正式ElegantBook编译及PDF逐页终验；其他三册继续原断点。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第9.1节线性函数与对偶空间（4例8题，共12项）。累计225例540道编号习题共765项，其中725项按可见题意独立推导且未列为待核，40项待原页核验（新增9.1-8正定对称变换映成对偶基的存在量词）。覆盖26/27节（96.30%）。补严对偶基换基方向、拉格朗日取值泛函、内积表示、对偶变换反序复合、共同非零点、零化子及有限余维、自然双对偶映射与正定对称变换的基构造。实际独立执行SymPy 512项精确断言全部通过。完整第9.1节复制至ctexbook兼容类实际执行XeLaTeX编译，消除初次Underfull警告，并增加needspace题目及标题分页保护，最终双遍生成5页，未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；提取1727个中文字符，无替换字符，5页缩略总览已检查。非正式ElegantBook全稿验收。GitHub Actions第571次运行select任务失败，正式编译任务跳过。正文提交 [a63b9e7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/a63b9e714ffd0cd0959a38091f5f188dbe513ea2)，复核与排版提交 [6ff5026](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/6ff5026d98f6f3647668bd01d0edd93589afd1b9)。下一断点第9.2节双线性函数。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第8.2节正交变换与对称变换（9例24题，共33项），第1至8章阶段正文已覆盖。累计221例532道编号习题共753项，其中714项按可见题意独立推导且未列为待核，39项待原页核验（新增8.2-3仅检验基向量内积不足以保证任意映射线性）。覆盖25/27节（92.59%）。补严保距映射线性性、镜面反射分解、Gram等距同构延拓、Jacobi互补子式、非实特征向量实虚部、Cayley变换、负特征值偶重与实平方根及反对称矩阵多项式正交条件。实际运行SymPy 1096项精确断言全部通过（具体题13、反射240、Cayley变换90、度量与对偶120、Gram矩阵30、正交分解180、实平方根60、互补子式348、非实特征向量15）。内容提要、4例8题采用ctexbook兼容类XeLaTeX双遍编译生成5页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取1935个中文字符、无替换字符，5页完成缩略总览检查；非完整章节或正式ElegantBook全稿验收。GitHub Actions第569次运行select任务失败，正式编译跳过。正文提交 [2abd29f](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/2abd29f09813223ba5bf6009c5dd9dd7b8d33d63)，复核提交 [24d9bf4](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/24d9bf42bf455c7321ff5d4d266ae352d04ab73a)。下一断点第9.1节线性函数与对偶空间。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第8.1节欧氏空间的内积及标准正交基（8例31题，共39项）。累计212例508道编号习题共720项，其中682项按可见题意独立推导且未列为待核，38项待原页核验（新增8.1-29等距点组独立性须非退化条件）。覆盖24/27节（88.89%）。校正内积定义、Gram--Schmidt投影分母及平方范数8/45，补严Gram矩阵秩判据、正交补、最近点、半正定不等式等号条件、非交换正交矩阵反证、度量矩阵下正交化及伴随关系。实际独立运行SymPy 585项精确断言全部通过；内容提要、例5与例7及习题10、19、29、31正文用ctexbook兼容类实际运行XeLaTeX两遍生成3页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取862个中文字符、无替换字符，3页均目视检查。仅为抽样编译，不是完整章节或正式ElegantBook全稿验收。GitHub Actions第567次运行select任务失败、正式编译跳过。正文提交 [17feeae](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/17feeae5e3780a157c6088f2008d587b5ad27dc3)，复核提交 [a7d6ed4](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/a7d6ed4e134848a80044fe4c05e2e18c3ba6c942)。下一断点第8.2节正交变换与对称变换。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第7.5节与矩阵相似有关问题的求法与证明（14例34题，共48项），第1至7章阶段正文已覆盖。累计204例477道编号习题共681项，其中644项按可见题意独立推导且未列为待核，37项待原页核验（新增7.5例9、7.5-19、7.5-23的分裂域条件）。覆盖23/27节（85.19%）。修正例7特征向量符号，补严相似下降、Schur定理、正规矩阵酉对角化、实正交标准形、参数矩阵、同时三角化与若当分拆。实际独立执行SymPy 602项精确断言全部通过（具体题42项、40组二至六阶矩阵560项）。14组代表性显示公式及中文说明以ctexbook兼容类XeLaTeX两遍生成2页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查，非正式ElegantBook全稿验收。GitHub Actions第565次运行select失败，编译跳过，步骤列表为空、日志接口404，根因未确认，未盲改全库工作流。正文提交 [c9032b7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c9032b7a4dfefe20bab6fce28d9ad80b2bc41cbe)，复核提交 [e49d52e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/e49d52e98816fc7dde2dc2ca9cb8d1a97b91f1a0)。下一断点第8.1节欧氏空间的内积及标准正交基。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第7.4节不变子空间的求法与证明（9例20题，共29项）。累计190例443道编号习题共633项，599项按可见题意独立推导且未列为待核，34项待原页核验（新增7.4-12幂零结论错误扩大到全空间、7.4-18固定特征参数与并集歧义、7.4-19公共特征向量缺非零空间及分裂条件）。覆盖22/27节（81.48%）。补严单若当块及简单谱下不变空间分类的必要性、重特征值下全部不变空间、无限维反例、完全可约性、互素因子核分解及高阶导数系数。实际独立执行SymPy 483项精确断言全部通过；14组代表性显示公式及中文说明以ctexbook兼容类实际执行XeLaTeX两遍生成2页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿验收。GitHub Actions第563、564次运行失败；第564次确认select任务失败、编译任务跳过，正式全稿尚无通过证据。正文提交 [5353af6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/5353af64b08096a78598b64ce3d76bb479cb2874)，复核提交 [86b9541](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/86b9541ab0a0f75389191764212a225a25acba2c)。下一断点第7.5节与矩阵相似有关问题的求法与证明。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第7.3节特征值与特征向量的求法与证明（12例21题，共33项）。累计181例423道编号习题共604项，573项按可见题意独立推导且未列为待核，31项待原页核验（新增7.3例4矩阵元素与对称结构冲突、7.3-7公共特征值数域、7.3-9实矩阵条件、7.3-21循环向量判据数域）。覆盖21/27节（77.78%）。校正例3行最简形符号、例10相似变换后的特征向量及习题1行列式中间式，补全谱映射、降阶恒等式、独立Cayley--Hamilton证明、奇异伴随矩阵及循环向量判据。实际独立运行SymPy 277项精确断言全部通过，其中37项具体题目、40组整数矩阵各6项共240项。16组代表性显示公式及中文说明用ctexbook兼容类实际执行XeLaTeX两遍生成2页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿验收。GitHub Actions第561、562次运行失败；第562次确认select任务失败、编译任务跳过，正式全稿尚无通过证据。正文提交 [f6bdea3](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f6bdea385a7a65dc7ccbe03c9993453bfd318928)，复核提交 [cd92531](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/cd925319f8818ffdbb03fe59245996097165b345)。下一断点第7.4节不变子空间的求法与证明。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第7.2节线性变换与矩阵（8例31题，共39项）。累计169例402道编号习题共571项，544项按可见题意独立推导且未列为待核，27项待原页核验（新增7.2-18根向量次数定义矛盾、7.2-27化零矩阵阶数及底域条件不足）。覆盖20/27节（74.07%）。校正例6特征向量分母符号与例7不变子空间基归属，补严换基、循环基、根子空间、同时正交对角化、矩阵空间变换与实多项式化零条件。实际运行SymPy 240项精确断言全部通过；16组代表性显示公式与中文说明以ctexbook兼容类实际运行XeLaTeX两遍生成2页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿验收。GitHub Actions第559、560次运行均失败；第560次确认select任务失败、编译任务跳过，正式全稿尚无通过证据。正文提交 [b567936](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/b56793693595f7fb81f5ed10244460eeea1b9a56)，复核提交 [3d6f172](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/3d6f172159e791b21d2e68d80c110dff3cb3f4aa)。下一断点第7.3节特征值与特征向量的求法与证明。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第7.1节线性变换及其运算（7例10题，共17项）。累计161例371道编号习题共532项，507项按可见题意独立推导且未列为待核，25项历史待核保留。覆盖19/27节（70.37%）。修正交换子加法的矩阵误写，补全幂等变换和差及合成投影证明、像核判据、有限真子空间之并、局部幂零统一指数与核列稳定性；补充有限域反例及交像反例。同步修正主稿首页滞后的统计和第6.3-16题误写的像空间等式。实际独立执行SymPy 1053项精确断言全部通过（12个二阶幂等矩阵的144种有序配对576项、64种交换配对192项、40组整数矩阵280项、反例5项）。代表性公式和中文说明以ctexbook兼容类XeLaTeX双遍编译生成2页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿验收。GitHub Actions本轮第557、558次运行均失败；第558次已核实select任务失败、编译任务跳过，正式全稿尚未获得通过证据。正文提交 [4ceb202](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4ceb202fdbc8dd34267e82cc7bb797715ca405b4)，复核提交 [7e55396](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7e553962937ff4849a0907b9d20bc53b148f76af)。下一断点第7.2节线性变换与矩阵。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第6.3节「关于直和问题的证明」（6例16题，共22项），本书累计154例361道编号习题共515项，其中490项按可见题意独立推导且未列为待核，25项待原页核验。覆盖18/27节（66.67%）。补严直和五种等价判据、维数公式、互素多项式核分解、Fitting分解、幂等投影、多个两两正交幂等变换、正交变换不变子空间及秩判据。习题6.3-6、6.3-14按当前识别文本均为假命题，已给反例及条件性修正，列为待原页核验。实际执行SymPy 212项精确断言全部通过，其中7项补充核验错误命题反例、非唯一补空间及像核构造的边界情形；完整第6.3节片段以ctexbook兼容类XeLaTeX两遍编译生成9页，日志无Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，中文可检索文本2311字、无替换字符，9页完成缩略总览及首末页目视检查。此为章节片段编译，非ElegantBook正式全稿验收。正文提交 [315a131](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/315a1317057e77b084c85fdd06f98df45ef5d95d)，记号修正 [6b096c7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/6b096c7c261da431ffedc90063dbe6d60ca5d2c2)，质检摘要更新 [ff165d1](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ff165d1577efcac9a64afd25bf4e28ebc6d6611b)，补充反例与边界核验 [76feaa8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/76feaa841c15581aa3f210a104ad97f088fab2ae)，清理校勘说明 [756ef10](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/756ef102921560d081e05ee1c5a5a0a39a482423)。GitHub Actions工作流第552—556次运行均在select步骤失败、编译步骤跳过；重跑第552次仍失败。日志接口返回404，失败原因未能确认；本轮章节片段已在当前XeLaTeX环境独立完成两遍编译。下一断点第7章线性变换。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第5.2节正定二次型及相关问题的证明与计算（12例35题，共47项）。第1至5章阶段性正文已覆盖，累计139例317道编号习题共456项，436项按可见题意独立推导且未列为待核，20项待核（新增5.2-6严格行列式不等式一阶例外、5.2-13正迹判据逆命题错误、5.2-15最小非零特征值存在条件、5.2-27加边行列式符号）。覆盖15/27节（55.56%）。补严正定判据、Lyapunov方程、Schur补、逐元素乘积、广义谱界、投影矩阵及循环矩阵；修订Hadamard不等式条件、负定行列式符号及分块合同变换符号。实际独立运行SymPy 308项精确断言全部通过；18组代表性显示公式及中文说明用ctexbook兼容类实际执行XeLaTeX两遍，生成2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿编译。正文提交 [c168803](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c168803167570d1d75a08c29cf1d0d799a839839)，复核提交 [c0d3cd0](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c0d3cd0ff53f48561479bfa80a13a2d791c00130)。下一断点第6.1节一些特殊线性(子)空间基与维数的求法与证明。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第5.1节化二次型为标准形的方法及应用（8例22题，共30项）。累计127例282道编号习题共409项，393项按可见题意独立推导且未列为待核，16项待核（新增5.1-3加边行列式符号、5.1-9对称性约定、5.1-16变量数冲突）。覆盖14/27节（51.85%）。补严惯性定律、配方及正交变换、顺序主子式、参数分类、奇异加边行列式、广义特征值精确根构造及反对称合同分解；习题13明确非零因子。实际独立运行SymPy 96项精确断言全部通过；19组代表性公式及中文说明用ctexbook兼容类XeLaTeX两遍编译，初版3页，精简样张标题并取消人为分页后再两遍编译为2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，最终两页均目视检查。非正式ElegantBook全稿编译。正文提交 [4baeebc](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4baeebccb0fb922fcf600cf348732461c0eabddf)，复核提交 [ab65cbc](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ab65cbca37e0867528314269386a76d0131b0738)。下一断点第5.2节正定二次型及相关问题的证明与计算。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第4.5节矩阵的若当标准形求法及应用（6例16题，共22项），第4章五节正文阶段性覆盖。累计119例260道编号习题共379项，366项按可见题意独立推导且未列为待核，13项待核；章节覆盖13/27节（48.15%）。重构Smith标准形、不变因子与行列式因子、最小多项式、若当块及换基、复共轭特征值、参数对角化。补审前节习题17全部八个实对称平方根，4.4-2、4.4-9、4.4-20新增原题域或措辞待核，习题24明确指数为正。实际执行SymPy 100项精确断言全部通过；ctexbook代表性公式片段XeLaTeX两遍生成2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。非正式ElegantBook全稿编译。正文提交 [e032fc0](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/e032fc060d9eeb943835c7a004b446a7774597db)，复核提交 [cb21a0a](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/cb21a0ab55dc17e5bcbe7e1e851e538ad2fe962a)。下一断点第5.1节化二次型为标准形的方法及应用。原稿不改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第4.4节矩阵的分解及应用（9例28题，共37项），累计113例244道编号习题共357项，347项按可见题意独立推导且未列为待核，10项历史待核仍保留。覆盖12/27节（44.44%）。校正满秩分解分块记号、QR算法与唯一性、SVD适用维数、正定平方根、同时三角化和广义特征值条件；明确第4.4-20题若要求正系数平方和还需B正定。SymPy实际执行163项精确/数值断言，全部通过：150个整数矩阵满秩分解重构、两组QR正交与乘积、LU乘积、正定主子式、广义特征多项式、幂零有限几何和及平方根残差。选取满秩分解、QR、SVD、极分解、同时合同对角化、LU等公式及中文说明，ctexbook兼容类XeLaTeX两遍编译生成2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，两页均目视检查。此非正式ElegantBook全稿编译。正文提交 [f572b8d](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f572b8d3872e096701ff9d6004c265e06653e9cb)，笔误修订 [95941e7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/95941e7307810172956a84a1168824fc777c9567)。下一断点第4.5节矩阵的若当标准形求法及应用。原稿未改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第4.3节矩阵的逆与伴随矩阵（9例26题，共35项），累计104例216道编号习题共320项，310项按可见题意独立推导且未列为待核，10项待核（新增4.3-16：维数冲突及缺少可逆条件，已给反例和修正版，待核原页）。覆盖11/27节（40.74%）。例5补全正整数参数m=1、3分类，例8明确零块的矩形维数，习题20给出全部相似解，习题26严格证明唯一零解。SymPy 实际独立运行395项精确断言全部通过；19组代表性显示公式及中文说明用ctexbook实际执行XeLaTeX两遍，生成2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，两页均已目视检查。此非正式ElegantBook全稿编译。正文提交 [ffb34f9](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ffb34f911565866146258339f2f5729b2377e262)，复核提交 [0e72737](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/0e72737b2a557571a666c1737415fb72b5333569)。下一断点第4.4节矩阵的分解及应用。原稿未改，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》第4.2节矩阵秩的证明完成14例26题（40项），累计95例190道编号习题共285项，其中276项按可见题意独立推导，9项历史待核仍保留。章节覆盖10/27节（37.04%）。补严 Sylvester 秩不等式等号条件、Frobenius 不等式限制映射证明、对合与幂等判据、Gram 秩公式的实数条件、反对称矩阵加边、任意独立行列交叉子式、伴随矩阵多项式证明及幂等直和分解；修正例9转置、例13分块符号、习题2下标。SymPy 独立执行262项精确断言，全部通过；以17组代表性显示公式及中文说明用ctexbook实际执行XeLaTeX两遍，生成3页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，3页均已查看。该测试非正式ElegantBook全稿编译，不等于全书逐页终验。正文提交 [577ac74](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/577ac74ea05dfdd46f5baa3de036461a442f5385)，复核提交 [88753e6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/88753e6ac0e63bc6c32bed0deb9dc535255c4648)。下一断点第4.3节矩阵的逆与伴随矩阵。原稿未改动，无新增零散文件。

前轮记录：赵礼峰《高等代数解题法》完成第4.1节矩阵的运算（11例23题），累计81例164道编号习题共245项，236项按可见题意独立推导且未列为待核，9项历史待核未关闭。覆盖9/27节（33.33%），下一断点第4.2节矩阵秩的证明。修正例1首行非零的隐含假设、例9余式常数项−49、例11归纳式遗漏平方，补足习题18基础解系的非零坐标选择，修正前言统计滞后。13道代表性矩阵题42项精确断言及习题8展开式12项附加断言均通过；15组显示公式及中文说明用ctexbook实际执行XeLaTeX两遍，生成2页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，两页预览均已检查。正式ElegantBook全稿未编译，不能将片段检查当作全书验收。提交 [327b520](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/327b5201a62ad90fdb903fa060cad9d90dc357c2)、[ad59092](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ad5909210bd5ded563db16e10c8a40a4873401c3)。

前轮赵礼峰记录：赵礼峰《高等代数解题法》已完成第1章四节、第2章两节及第3章3.1—3.2节，共8/27=29.63%章节覆盖；累计70例141道编号习题共211项，202项按可见题意独立推导，9项待核（1.1-3、1.3-7、1.4-4、2.1-8、2.2-2、3.1-1、3.2-1、3.2-24、3.2-29）。第3.2节新增10例34题；例3.2-1按可见方程得相容条件2a+b-c-d=0，与原稿结论冲突；习题3.2-24可见右端符号下不存在同解参数；习题3.2-29补充n≥2限制并给出n=1反例。实际执行SymPy 56组精确复算，全部通过；第3.2节ctexbook兼容片段XeLaTeX两遍生成4页，日志无Overfull、Missing character、Undefined control sequence或TeX错误，并逐页检查；第2.2节片段5页也已两遍编译和视觉检查。提交 [4e49b69](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4e49b6993f69c3c8986e5e46ee32d3344d67bf1a)。GitHub正式工作流已触发，但select任务失败、编译任务跳过，日志接口404，原因未明；正式ElegantBook全稿编译和PDF逐页终验未完成。下一断点第4章4.1节矩阵的运算。

本轮最新进度（2026-11-30）：新增25项（钱吉林12题、刘洪星6例、徐仲等7例），其中22项按可见题意独立推导且未列待核，3项原页待核；赵礼峰存量复审2项，不重复计数。四册累计1431项、1354项独立推导、77项原页待核（94.62%，非全书终审率）。
- 钱吉林：题318--329，进入矩阵分解，补齐满秩分解的坐标矩阵、最少秩一项数、初等矩阵分解、极分解与QR唯一性、QR数值校正及矩形SVD。326底域条件、329矩形维数冲突保留原页待核。累计329项、309项独立推导、20项待核，完整覆盖12/26节（46.15%），下一题330。[正文提交 0414bfe](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/0414bfed77bbff81556e523efa4789794c10d0bb)。
- 刘洪星：例3.29--3.34，补严伴随矩阵的可解性、三对角矩阵递推及一阶边界、参数与通解；3.30末行幂次冲突给出反例，保留原页待核。累计149项、142项独立推导、7项待核，下一例3.35。[正文提交 288371c](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/288371cf837a94b8707fd9cfa24643ac97efe746)。
- 徐仲等：完成2.3.15全部七例，补无除法行列式公式、Peano展开、乘积上限及单位根等于1的边界；第二章2.3.1--2.3.15阶段覆盖完成。累计177例、168例独立推导、9例待核，下一专题3.3.1。[正文提交 b0bbff3](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/b0bbff3727c0d91ece94dbf787cad16a576b069b)。
- 赵礼峰：复审3.2-24、4.4-2，重新核算原识别系统(I)，补齐修正系统同解的充分性及交换矩阵共同三角化的精确底域条件；原页仍待核，776项、735项独立推导、41项待核不变。[正文提交 8be26a7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/8be26a7c903c61701834b0b916e5797a8aded873)。
- 实际执行643项SymPy精确断言全部通过，涵盖满秩分解、初等矩阵乘积、QR、三对角行列式、参数方程、行列式闭式、正项数、差分极限及同解系统。有限算例不替代一般证明。
- 四册8个代表性题段采用ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取1041个汉字、无替换字符，4页缩略总览已检查。抽样不代表全部25项或正式全稿验收。
- 本地kpsewhich未找到elegantbook.cls；GitHub Actions第675--678次运行均失败，第678次任务接口未返回具体步骤，根因未确认，正式构建未验收。四册source.md未改，无新增零散仓库文件。

四册新增中文教辅当前队列（正文阶段覆盖不等于全书终审率）：

| 书目 | 已重构范围 | 逐题复审 | 下一步 |
| --- | --- | --- | --- |
| 赵礼峰 | 27/27节（100%） | 776项、735项独立推导、41项待核 | 原页回查及终审 |
| 钱吉林 | 12/26节（46.15%），题1--329 | 329项、309项独立推导、20项待核 | 第四章第5节题330 |
| 刘洪星 | 第一、二章87例28练习及第三章例3.1--3.34 | 149项、142项独立推导、7项待核 | 例3.35 |
| 徐仲等 | 第一章1.3.1--1.3.11及第二章2.3.1--2.3.15 | 177例、168例独立推导、9例待核 | 第三章3.3.1 |

四册尚未完成最终质检；正式ElegantBook全稿构建与PDF逐页终验尚未通过。

上一轮历史进度（2026-11-30）：新增22项（钱吉林8题、刘洪星6例、徐仲等8例），均按可见题意独立推导且未新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1406项、1332项独立推导、74项原页待核（94.74%，非全书终审率）。
- 钱吉林：题310--317，完成第四章第4节分块矩阵；修正310秩项重复、312块尺寸、313零根指数、316合同减号，317加强为精确秩及完整核表达。累计317项、299项独立推导、18项待核，完整覆盖12/26节（46.15%），下一题318（矩阵分解）。[正文提交 f1e9e02](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f1e9e02458f9081d6994747499b00022464be20e)。
- 刘洪星：例3.23--3.28，补齐参数方程全部解与基础解系，修正3.24奇异参数负号、3.27系数向量尺寸，3.28以良定义映射和延拓替代提前使用待证结论的证明。累计143项、137项独立推导、6项待核，下一例3.29。[正文提交 cfd90d7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/cfd90d761e73f989770f2d7b30fa454c484d60f7)。
- 徐仲等：完成2.3.14例5--12，补严矩阵方程相容性、仿射组合、插值次数上界、零节点边界；该专题十二例阶段覆盖完毕。累计170例、161例独立推导、9例待核，下一专题2.3.15。[正文提交 f227c54](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f227c540d6e30e60600e1bbda93944a0ce0b5660)。
- 赵礼峰：复审3.2-27、3.2-29，补齐重复节点的全部解与伴随矩阵秩分类；3.2-29阶数条件仍待原页核验。776项、735项独立推导、41项待核不变。[正文提交 4bcc41b](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4bcc41bafee2bcc326db07ac914388865d429887)。
- 实际执行1245项SymPy精确断言全部通过，涵盖矩形乘积特征多项式、非零特征值核维数、分块合同、精确秩、反对称加边、参数方程、核基、插值及伴随秩分类。有限算例不替代一般证明。
- 四册8个代表性题段采用ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取965个汉字、无替换字符，已查看4页缩略总览。抽样不代表全部22项或正式全稿验收。
- 仓库自带templates/elegantbook.cls，本地kpsewhich未找到该类且git ls-remote因GitHub域名无法解析失败；GitHub Actions第671--674次运行均失败，正式构建未验收。四册source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增27项（钱吉林12题、刘洪星6例、徐仲等9例），其中26项按可见题意独立推导且未列待核，1项新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1384项、1310项独立推导、74项原页待核（94.65%，非全书终审率）。
- 钱吉林：题298--309，进入分块阵，修复298从代数重数错误推出核维数的论证，补显式核同构、Schur补、非交换分块求逆与交织关系；303题原识别缺因子B及可逆条件，给反例并按修正题面证明，保留原页待核。累计309项、291项独立推导、18项待核，完整覆盖11/26节（42.31%），下一题310。[正文提交 67a39b8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/67a39b8977addb2a69bbccfdd18cf9f07d7e5ccd)。
- 刘洪星：例3.17--3.22，修正3.17行列式指数、3.21仿射表示符号，明确齐次全部解才构成子空间及仿射维数与张成空间维数的区别。累计137项、131项独立推导、6项待核，下一例3.23。[正文提交 f9a1334](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f9a13341c8681aaff42c80a5a1865128fe7b0421)，[断点修订 f2c5e1f](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f2c5e1fe7aaab0da8b116014c15e0d99583cfdb0)。
- 徐仲等：完成2.3.13全部五例及2.3.14前四例，区分余子式与代数余子式，补Cramer法则证明、Lagrange插值及一阶边界。累计162例、153例独立推导、9例待核，下一专题2.3.14例5。[正文提交 0179892](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/0179892e05cb5db4c4f2a7d4b24d6c349b078ca8)。
- 赵礼峰：复审2.2-2、3.1-1，补无除法秩一展开、低阶边界与替换基充要条件；原稿缺失等式及附加条件仍待核。776项、735项独立推导、41项待核不变。[正文提交 bf5c4eb](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/bf5c4ebbb012648187e3772e2bcfa51c2d7c46c3)。
- 实际执行515项SymPy精确断言全部通过，涵盖矩形核同构、Schur补、非交换分块逆、块列置换、秩一矩阵、余子式、插值及替换基。有限算例不替代一般证明。
- 四册8个代表性题段采用ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取784个汉字、无替换字符，已查看4页缩略总览。仅为抽样，不代表27项全部正文或正式全稿验收。
- 仓库自带templates/elegantbook.cls，但本地kpsewhich仍未找到该类；GitHub Actions第666--669次运行均失败，正式构建未验收。四册source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增25项（钱吉林11题、刘洪星7例、徐仲等7例），其中24项按可见题意独立推导且未列待核，1项新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1357项、1284项独立推导、73项原页待核（94.62%，非全书终审率）。
- 钱吉林：题287--297，完整覆盖第四章第3节矩阵的秩；补严幂的秩稳定、幂等矩阵直和、广义逆全部解、合同与相似区别、任取独立行列的非零交叉子式。累计297项、280项独立推导、17项待核，完整覆盖11/26节（42.31%），下一题298（第4节分块阵）。[正文提交 f9d85e0](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f9d85e02bcf164e36d323dad3e8a190562176158)。
- 刘洪星：例3.10--3.16，补充系数矩阵与商空间证明、参数完整分类、两级原像全部解、循环向量的最小多项式。例3.10按可见系数22复算，D组确实相关。累计131项、125项独立推导、6项待核，下一例3.17。[正文提交 1084e7b](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/1084e7b55900e3dc3ada00d6c2d67e3eec973686)。
- 徐仲等：完成2.3.11三例及2.3.12四例，补严四阶行列式的多项式符号、乘积分解、重根及行列式恒为零的情况。2.3.11例3可见识别稿根幂和与系数幂和冲突，给出反例并按根幂和独立重构，保留原页待核；例号按上下文恢复。累计153例、144例独立推导、9例待核，下一专题2.3.13。[正文提交 c86c837](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c86c8377bb6da720774d5364b5ab9e56d80b87f4)。
- 赵礼峰：复审例9.2-2、9.2-3，补充换基的对称/反对称部分核验及双曲平面的正交直和分解。776项、735项独立推导、41项待核不变。[正文提交 a873abe](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/a873abeb2ce15a87cd0016ea0aeb05181b76f428)。
- 实际执行995项SymPy精确断言，全部通过，涵盖幂秩、幂等矩阵、秩分解交叉子式、严格对角占优、广义逆、参数方程组、原像、乘积行列式、根幂和及换基反对称部分。有限算例不替代一般证明。
- 四册8个代表性题段使用ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页；日志未发现Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取699个汉字、无替换字符，已查看4页缩略总览。仅为抽样，非25项全部正文或正式全稿验收。
- 仓库自带templates/elegantbook.cls，但本地文件系统未找到该类，GitHub域名无法解析；正式全稿构建未执行成功。GitHub Actions第662--665次运行全部失败，仍不能判定根因。四册source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增29项（钱吉林14题、刘洪星9例、徐仲等6例），其中28项按可见题意独立推导且未列待核，1项新增原页待核；赵礼峰存量复审1项，不重复计数。四册累计1332项、1260项独立推导、72项待原页核验（94.59%，非全书终审率）。
- 钱吉林：题273--286，完成第四章第2节，进入第3节矩阵的秩。补齐Sylvester与Frobenius秩不等式的取等条件、零乘积的构造、非交换反例、参数必要充分性及一阶伴随例外。累计286项、269项独立推导、17项待核，完整覆盖10/26节（38.46%），下一题287。[正文提交 bf2d3e5](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/bf2d3e54fee4628aa35bab3bba86d01fdaa5e202)。
- 刘洪星：第三章例3.1--3.9，重构相容性、Vandermonde方程、整数矩阵有理特征值、正规方程、Pascal矩阵；例3.9按自然题面规律独立求解，原识别消元末项下标冲突，留原页待核。累计124项、118项独立推导、6项待核，下一例3.10。[正文提交 c889fb6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c889fb6af1fd47b40640551bcc0f47c8bbc010b6)，[校勘提交 4710b16](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4710b166dbef3a0cd742fe5bc524b3bf918920ed)。
- 徐仲等：2.3.10全部6例，补严降幂排列符号、缺幂的系数比较、加边法、重复节点及低阶边界。首例编号由相邻编号恢复。累计146例、138例独立推导、8例待核，下一专题2.3.11。[正文提交 8693ef5](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/8693ef53103c54e57170046dd65599025974b2c9)。
- 赵礼峰：复审9.1-8，补充给定正定算子对应全部对偶基的参数化，原页量词仍待核。776项、735项独立推导、41项待核不变。[正文提交 663393e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/663393e09f8339b3843e9119eab9918d6a05fa30)。
- 独立执行868项SymPy精确断言，全部通过，涵盖秩不等式、核空间零乘积构造、参数矩阵秩、移位矩阵、Pascal分解、正规方程、Vandermonde恒等式及正交基参数化。有限算例不替代一般证明。
- 四册代表性段落使用ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页，日志未发现Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取456个汉字，无替换字符，4页缩略总览已查看。仅为抽样，不代表29项全部正文或正式全稿验收。
- 仓库已包含templates/elegantbook.cls；本地kpsewhich未找到该类，且本地GitHub域名无法解析，不能直接获取仓库模板进行正式构建。GitHub Actions第657--660次运行均失败；第656次任务接口没有具体步骤记录，无法确认根因。正式全稿构建未验收。四册source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增35项（钱吉林15题、刘洪星14项、徐仲等6例），均按可见题意独立推导，未新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1303项，1232项独立推导且未列待核，71项原页待核（94.55%，非全书终审率）。
- 钱吉林：题258--272，补逆矩阵存在条件，纠正263右下元、265占优证明系数比值、266列占优方向及272特征多项式常数项符号。累计272项、255项独立推导、17项待核，完整覆盖9/26节（34.62%），下一题273。[正文提交 7c32820](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7c328204aa5f6f0acd95873a29bc0170e8cc61ba)。
- 刘洪星：例2.41--2.42及练习二12道编号题，补全秩一、秩二更新、循环矩阵、Vandermonde导数及低阶边界。第二章42例与练习二12题连续覆盖，累计87例及28道练习共115项、110项独立推导、5项待核，下一断点第三章线性方程组。[正文提交 fefd52b](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/fefd52beb799be2bae118090bbb6f5ab8b74fe52)，[排版修订 16596aa](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/16596aaf1f49b8c1e0e34c92c67e2f405f165d02)。
- 徐仲等：2.3.8升阶法3例及2.3.9相邻行列差3例完成，补齐无除法形式、逆序符号及距离矩阵的截断结论；2.3.8例1编号依据相邻编号恢复。累计140例、132例独立推导、8例待核，下一专题2.3.10。[正文提交 d48301d](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/d48301d6dc25a3fc9c15d955b41d1af96435deef)。
- 赵礼峰：复审9.2-1、9.2-5，补充无限维反例及根基商空间诱导非退化双线性型的证明，776项、735项独立推导、41项待核不变。[正文提交 7bf8e0a](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7bf8e0a0a904fddc3a2145f2c4dea1d1b63535ec)。
- 本轮实际执行592项SymPy精确断言全部通过，覆盖逆矩阵、Cayley变换、伴随乘法、秩一/秩二更新、严格对角占优、代数余子式、距离矩阵、循环行列式及Vandermonde导数。有限算例不替代一般证明。
- 四册代表性段落以ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取603个汉字、无替换字符，4页缩略总览已检查。仅为代表性段落抽样，非35项完整正文或ElegantBook正式全稿验收。
- GitHub Actions第652--655次运行均失败；本地环境未找到elegantbook.cls，正式全稿构建未验收。四册原稿source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增31项（钱吉林15题、刘洪星8例、徐仲等8例），均按可见题意独立推导且未新增待核；赵礼峰存量复审2项，不重复计数。四册累计1268项，1197项独立推导且未列待核，71项原页待核（94.40%，非全书终审率）。
- 钱吉林：题243--257，纠正245第二行首元、247逆矩阵元素、252四次幂展开及逆矩阵公式；补足双侧逆及非交换因子次序。累计257项、240项独立推导、17项待核，完整覆盖9/26节（34.62%），下一题258。[正文提交 5a86e2d](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/5a86e2d8a02fd20cb7b45741592b5b6ed9dd595a)，[题245数据补齐 ddd0b10](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ddd0b10470698af6ae58f9968991800e45ab4937)。
- 刘洪星：例2.33--2.40，秩分解统一分块行列式证明，例2.35第二问纠正为-2，补严秩一更新与左右核。累计101项、96项独立推导、5项待核，下一例2.41。[正文提交 d4f5128](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/d4f5128f5a7a3237bda4f8b450b60af0582fe7f5)。
- 徐仲等：完成2.3.6两例及2.3.7六例，补严Hessenberg递推、逆序置换与秩一行列式边界。累计134例、126例独立推导、8例待核，下一专题2.3.8。[正文提交 1a62011](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/1a620113bc903d094e4f1915016aada85a462d60)。
- 赵礼峰：复审9.2-2与9.2-3，补充矩阵双线性型左右根基、惯性指数及全部标准正交基。776项、735项独立推导、41项待核不变。[正文提交 f6f3484](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f6f34849e87d521a8ca735d0df3beef0ff34b99f)。
- 本轮实际执行532项SymPy精确断言全部通过，涵盖矩阵求逆、商环多项式恒等式、Hessenberg及行和行列式、分块秩分解、余子式、Kronecker积秩及正交基。有限算例不替代一般证明。
- 四册代表性段落以ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取309个汉字、无替换字符，4页缩略总览已检查。仅为代表性段落抽样，非31项完整正文或ElegantBook正式全稿验收。
- GitHub Actions第647--650次运行均失败；本地环境未找到elegantbook.cls，正式全稿构建未验收。四册原稿source.md未改，无新增零散仓库文件。

上一轮历史进度（2026-11-30）：新增25项（钱吉林9题、刘洪星8例、徐仲等8例），其中24项按可见题意独立推导且未列待核，1项新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1237项，1166项独立推导且未列待核，71项原页待核（94.26%，非全书终审率）。
- 钱吉林：题234--242，题239题干和中间解答符号冲突，按题干回乘验证并保留原页待核；题240纠正矩阵结果(2,2)元为1而非0。累计242项、225项独立推导、17项待核，完整覆盖9/26节（34.62%），下一题243。[正文提交 cd521b4](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/cd521b42a9c0967ff066b4766975b077a5ce76fe)。
- 刘洪星：例2.25--2.32，补足正交矩阵异号、无需交换的块相似、矩形乘积降阶及奇异主元多项式恒等证明。累计93项、88项独立推导、5项待核，下一例2.33。[正文提交 60eca44](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/60eca445cb386b4a7bf2c82233b3bbbf3ca0e736)。
- 徐仲等：2.3.4两例和2.3.5六例全部重构，补齐箭形零参数、重根递推及一阶方程无解边界。累计126例、118例独立推导、8例待核，下一专题2.3.6。[正文提交 abce21e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/abce21e09ad420f5534442b3a6539ce90007844b)。
- 赵礼峰：复审9.2-4及9.2-6，补严左正交直和充要条件与实自对偶基充要条件；776项、735项独立推导、41项待核不变。[正文提交 3c2a566](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/3c2a566acd459823cbb0a29930c91e4d02bc0b10)。
- 实际执行739项SymPy精确断言，全部通过；覆盖矩阵求逆回乘、正交阵、矩形乘积、奇异分块行列式、箭形及三对角递推、投影恒等式。有限算例不替代一般证明。
- 四册代表性段落以ctexbook兼容类实际执行XeLaTeX双遍编译，生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF提取472个汉字、无替换字符，4页缩略总览已检查。仅为代表性段落抽样，不是25项完整正文或ElegantBook正式全稿验收。
- GitHub Actions第643--646次运行均失败；本地环境缺少elegantbook.cls，正式全稿构建未验收。原稿source.md未修改，无新增零散文件。

上一轮历史进度（2026-11-30）：新增29项（钱吉林9题、刘洪星8例、徐仲等12例），其中28项按可见题意独立推导且未列待核，1项新增原页待核；赵礼峰存量复审2项，不重复计数。四册累计1212项，1142项独立推导且未列待核，70项原页待核（94.22%，非全书终审率）。
- 钱吉林：题225--233连续重构；第四章第1节题198--226完成，进入第2节伴随矩阵与逆矩阵。题227纠正奇异二阶矩阵二次伴随的论证，题233纠正分块逆的负号。累计233项、217项独立推导、16项待核；完整覆盖9/26节（34.62%），下一题234。[正文提交 d4df7ce](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/d4df7cea8fba0b9f2d34cb0dd76a5dd7a0875ce6)。
- 刘洪星：例2.17--2.24共8例，补严低阶秩、伴随奇异分支、分块主元可逆性及双层行列式的标量幂；累计69例及16道练习共85项、80项独立推导、5项待核；下一例2.25。[正文提交 f2e91f6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f2e91f6eb17f692c498e5eb502d91015e5297ff0)。
- 徐仲等：2.3.3全部12例，补齐双对角结构、循环展开与方程通解；例11按可见结构正确结果为2^(n+1)-2，原答案2^(n+1)-1，保留原页待核；并复查上轮2.3.1例4的三次项枚举说明。累计118例、110例独立推导、8例待核；下一专题2.3.4。[正文提交 e4831b7](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/e4831b73c481186fa51b284586c0b1e036f91aec)。
- 赵礼峰：复审5.2-13与7.4-19，补齐迹最小化的取等判据和最优解集合，以及交换算子族共同特征向量、同时三角化的归纳证明；776项、735项独立推导、41项待核不变。[正文提交 fabcfae](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/fabcfae26020136131fe062a156f53f791c0450e)。
- 实际执行395项SymPy精确断言全部通过，覆盖矩阵二次伴随、分块求逆、合同、秩二行列式、循环及双对角行列式、参数方程组、迹最小化等。另枚举上一轮四阶行列式的高次项，核对四次项15及三次项抵消。有限算例不替代一般证明。
- 四册代表性段落以ctexbook兼容类执行XeLaTeX双遍编译，生成4页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，PDF提取834个汉字、无替换字符，4页缩略总览已检查。仅为代表性段落抽样，非29项完整正文或ElegantBook正式全稿验收。
- GitHub Actions第639--642次运行均失败；本地环境未安装ElegantBook类，正式全稿构建仍未验收。原稿source.md未修改，不新增零散文件。

上一轮历史进度（2026-11-30）：新增26项（钱吉林7题、刘洪星8例、徐仲等11例），均按可见题意独立推导且未新增待核；赵礼峰存量复审2项，不重复计数。四册累计1183项，1114项独立推导且未列待核，69项原页待核（94.17%，非全书终审率）。
- 钱吉林：题218--224，修正题218行列式为-2，补严秩一方程通解、三阶零一行列式可达性、循环矩阵下标、奇异矩阵递推求和。累计224项、208项独立推导、16项待核；完整覆盖8/26节，下一题225。[正文提交 2b71eac](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/2b71eac098949068548bba9b0af448f4728f72d8)。
- 刘洪星：例2.9--2.16，补齐秩一更新的奇异情形及零节点，纠正例2.15五次单位根行列式平方为125而非-125。累计61例及16练习共77项、72项独立推导、5项待核；下一例2.17。[正文提交 54846d2](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/54846d24577e483d0c0c0aa6e00964d2717c36aa)。
- 徐仲等：2.3.1六例、2.3.2五例，补足一阶排列边界、行列式导数符号、反对称下标与重复节点的Vandermonde证明；附带极限示例未额外计数。累计106例、99例独立推导、7例待核；下一专题2.3.3。[正文提交 ba845eb](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/ba845eb3a1414cc4d2106a51352ebcb160051c6c)。
- 赵礼峰：复审5.2-15与6.3-14，补严半正定最佳谱界及等号条件、直和投影与一般线性泛函的补空间判据；776项、735项独立推导、41项待核不变。[正文提交 1c21f52](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/1c21f523578b734a45bbdbddb79979d4cb06b32d)。
- 实际执行903项精确断言全部通过，含512个三阶零一矩阵穷举及可达值校验、矩阵递推、秩一行列式、Vandermonde变形、循环矩阵结式、圆分多项式判别式、逆序数和投影恒等式。有限算例不替代一般证明。
- 四册各两个代表性段落以ctexbook兼容类执行XeLaTeX双遍编译，生成4页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，PDF提取601个汉字、无替换字符，4页缩略总览已检查。仅为代表性段落抽样，非26项完整正文或ElegantBook正式全稿验收。
- GitHub Actions第635--638次运行均失败；本地环境未安装ElegantBook类，正式全稿构建仍未验收。原稿source.md未修改，不新增零散文件。

上一轮历史进度（2026-11-30）：新增31项（钱吉林10题、刘洪星8例、徐仲等13例），其中30项独立推导且未列待核，1项新增原页待核；赵礼峰复审存量2项，不重复计数。四册累计1157项，1088项独立推导且未列待核，69项原页待核（94.04%，非全书终审率）。
- 钱吉林：题208--217连续重构；题209不假设单位阵属于集合，题211明确实/复对称区别，题212修正求和下标，题216补齐对合矩阵参数遗漏。累计217项、201项独立推导、16项待核；完整覆盖8/26节（30.77%），第四章第1节部分覆盖，下一题218。[正文提交 39630eb](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/39630ebeed19c1809e26777543d53589e19c1a81)。
- 刘洪星：第二章定义、性质及例2.1--2.8共8例重构，补齐循环行列式符号、秩一插值法、三对角零参数、Cauchy非零分母条件。累计53例及16道练习共69项、64项独立推导、5项待核；下一例2.9。[正文提交 649880c](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/649880c26a7892ed6c7c6e9253aae23eb9d056bf)。
- 徐仲等：1.3.9两例、1.3.10一例、1.3.11十例全部重构；1.3.11例7五项分式缺少一项，给出反例与六项修正版，保留原页待核。累计95例、88例独立推导、7例待核；第一章1.3各专题覆盖至1.3.11，下一断点第二章行列式，章前其他材料另核。[正文提交 2b64b03](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/2b64b039cd29bf160a83b316b9d4cf76e5e27a2c)。
- 赵礼峰：复审1.4-4共轭节点条件的精确充要阈值与7.4-18广义特征空间直和、并集成为子空间的判据；累计776项、735项独立推导、41项待核不变。[正文提交 38cf225](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/38cf225a976061a761fedff7508c69e933d4443d)。
- 实际运行267项SymPy精确断言全部通过，覆盖矩阵幂与对合、循环及三对角行列式、秩一插值、Cauchy行列式、对称多项式和根的变换等。初次测试Cauchy比值使用了Python浮点除法，改为精确有理数后完整重跑。有限算例不替代一般证明。
- 四册各两个代表性段落以ctexbook兼容类执行XeLaTeX双遍编译，生成4页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，PDF提取656个汉字、无替换字符，4页缩略总览已检查。仅为抽样，不是31项完整正文或ElegantBook正式全稿编译。
- GitHub Actions第631--634次运行均失败；第634次select及四册保底任务均失败且各自steps为空，日志接口未能读取，根因未确认。没有将抽样编译冒充正式全稿验收。四册source.md未改，不新增零散文件。

上一轮历史进度（2026-11-30）：新增46项（钱吉林10题、刘洪星16道练习、徐仲20例），其中43项按可见题意独立推导且未列待核，3项新增原页待核；赵礼峰复审存量2项，不重复计数。累计1126项，1058项独立推导且未列待核，68项原页待核（93.96%，非全书终审率）。
- 钱吉林：题198--207连续重构，纠正题199幂矩阵错项、题201漏答、题203相似类量词，补齐幂等矩阵、带符号置换、秩一投影及非交换性边界。累计207项、191项独立推导、16项待核，完整覆盖8/26节（30.77%）；第四章第1节部分覆盖，下一题208。[正文提交 f812a37](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f812a3745dc6e9362d4b9e1aa02ce6b550a4204b)。
- 刘洪星：练习一16题全部重构，第一章可见例题及章末练习已覆盖；第10题零多项式边界有反例，非零修正版独立证明，原页待核。累计45例及16练习共61项、56项独立推导、5项待核。下一断点第二章行列式。[正文提交 8021451](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/80214511fa8082dff9b8875857e9788595dbea82)。
- 徐仲等：1.3.8全部20例重构，修正例1四重根、例2六次单位根条件及充分性，例5题干与原解指数冲突、例13复根与实根范围冲突均保留待核。累计82例、76例独立推导、6例待核；下一专题1.3.9。[正文提交 78f8ace](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/78f8ace5d183d3f332e9e4091f81a79dc5979c49)。
- 赵礼峰：补核1.3-7附录中的截断指数公式及2.1-8幂差行列式的阶数，增加任意节点恒等式并涵盖零节点、重复节点；776项、735项独立推导、41项待核不变。[正文提交 c952879](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c952879af4e0b94e043e1a9a4c9784af7c9fad06)。
- 实际执行178项SymPy精确断言，全部通过；初次测试整数系数最大公因式未首一化，修正后完整重跑。有限算例不替代一般数学证明。
- 四册代表性正文使用ctexbook兼容类执行XeLaTeX双遍编译，初次7页包含章起始空白页，采用openany后重新双遍编译生成4页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取268个汉字、无替换字符，4页缩略总览已检查。不是46题完整正文或ElegantBook正式全稿验收。
- GitHub Actions第627--630次运行均失败；正式全稿编译及逐页终验尚未完成，历史原页待核不销项。原始source.md未改动，不增加零散仓库文件。

上一轮历史进度（2026-11-30）：新增17项（钱吉林7题、刘洪星5例、徐仲5例），均按可见题意独立推导且未新增待核；赵礼峰复审存量2项，不重复计数。四册累计1080项，1015项独立推导且未列待核，65项待原页核验（93.98%，非全书终审率）。
- 钱吉林：题191--197连续重构；题192复核参数及三独立特解的存在性，题193纠正原识别稿中间方程符号，题194给出坐标泛函构造及最少独立方程数，题195统一矩阵通解，题196修正右端下标并补逆命题，题197用右逆简证。第三章全部完成阶段重构，完整覆盖8/26节（30.77%），累计197项、181项独立推导、16项待核；下一题198。提交 [a91f5c6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/a91f5c6f1024c3295f0be9de112ef3c0646fe9c9)。
- 刘洪星：例1.41--1.45共5例，完成对称多项式专题，补严消首项算法、根重数、等差复根和实根的条件区别及牛顿递推。累计45例、41例独立推导、4例待核；下一断点练习一第1题，练习与例题分别编号。提交 [27607b9](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/27607b9078645a1a8cabc99e450d57aa25c3a5d2)。
- 徐仲等：1.3.7重因式专题五例全部完成，补齐零次、一阶边界，修正首一最大公因式措辞及一般不可约分解的次数公式。累计62例、58例独立推导、4例待核；下一专题1.3.8。提交 [634bf79](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/634bf79573b01224f4f768f613f888b1aeb43de9)。
- 赵礼峰：复查9.1-8、9.2例5，明确同一对偶基算子在不同基下的矩阵，补正交解空间精确维数及非退化双线性型反例；纠正卷首与卷末统计不一致。累计776项、735项独立推导、41项待核不变。提交 [b1fcd85](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/b1fcd85293b7cdbc8edd3d42a30560185219c6e6)。
- 实际运行SymPy精确断言207项全部通过；初次脚本布尔矩阵比较错误已修正后完整重跑。覆盖线性方程组、行变换、整数逆矩阵、对称式、牛顿和、重因式及双线性型维数分类。有限算例不代替一般证明。
- 四册代表性公式与短段落合成ctexbook兼容样稿，实际XeLaTeX双遍编译3页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，提取256个汉字、无替换字符，3页缩略总览已检查；不是新增17题的完整正文或正式ElegantBook全稿编译。
- GitHub Actions第623--626次运行均失败，第626次的select及四册保底编译任务均失败，正式全稿编译及PDF逐页终验仍未完成。原页尚未取得，历史65项待核不销项；原始source.md不改，不新增零散文件。

上一轮历史进度（2026-11-30）：四册新增31项（钱吉林题181--190共10项、刘洪星例1.34--1.40共7项、徐仲等1.3.6专题14例），其中28项按可见题意独立推导，3项因原题识别或条件歧义保留待核；赵礼峰存量复审不重复计数。四册累计重构1063项，其中998项独立推导且未列待核，65项待原页核验（93.89%；该比例仅表示按可见题意完成独立推导的占比，不等于全书终审率）。
- 钱吉林：新增题181--190共10项；181--184、186--190共9项完成独立推导，题185第二组直线的两个平面方程在原识别稿中完全重复，未擅自补写下标4，保留原页待核，并仅给出条件性秩判据。累计190项、174项独立推导、16项待核；完整阶段覆盖7/26节（26.92%），第三章第3节仍为部分重构，下一题191。正文与复审提交 [7751ea8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7751ea81d9aa3b3714912bb70ff5fd7fbf4d3d9d)。
- 刘洪星：新增例1.34--1.40共7项，全部完成独立推导且未新增待核。例1.35补齐四根配对与常数项差；例1.36以 Bézout 恒等式证明数域封闭取逆；例1.37用共轭根分解证明非负实多项式是两平方和；例1.39用倒数多项式完成根集封闭证明。累计40项、36项独立推导、4项待核（1.9、1.17、1.26、1.31），下一例1.41。正文与复审提交 [7751ea8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7751ea81d9aa3b3714912bb70ff5fd7fbf4d3d9d)。
- 徐仲等：完成原书1.3.6全部14例的正文重构；其中12例完成独立推导，例10若允许素数$p=2$则原结论不成立，例12若底域$P$不限定为$\mathbb Q$则存在反例，两项均已明确给出反例/修正版并保留原页待核。累计57例、53例独立推导、4例待核（原有1.3.2例3、1.3.3例12及本轮例10、例12），下一专题1.3.7。正文与复审提交 [7751ea8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7751ea81d9aa3b3714912bb70ff5fd7fbf4d3d9d)。
- 赵礼峰：776项中735项独立推导、41项待原页核验，27/27节仍仅表示正文阶段覆盖；本轮不重复计数，继续按41项待核清单回原页并做全书数学一致性终审。
- 本轮新增内容实际执行343项SymPy精确断言，全部通过；覆盖参数行列式、秩与核维数不等式、因式分解恒等式、Eisenstein系数、倒数多项式及奇偶性边界。有限算例不替代一般证明。
- 三段新增正文分别用ctexbook兼容类执行XeLaTeX双遍编译：钱吉林6页、刘洪星4页、徐仲等6页，共16页；日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误，PDF提取中文字符分别为1080、822、1523，无替换字符；首末页及代表性中间页已目视检查。该结果是新增片段兼容编译，不是ElegantBook正式全稿编译。
- GitHub Actions第620次运行在select任务失败，正式编译任务被跳过；随后在现有workflow增加四册保底矩阵（提交 [4ec3120](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/4ec3120744042a704f44a3d6ad35c2e59b4d8760)）。第622次运行的select仍失败，但已触发四册保底编译任务；四个任务均失败且无日志链接，日志接口返回404，无法确认失败环节。故不把片段兼容编译冒充正式全书验收。四册原始source.md均未改动，不重复录入原稿，不新增零散文件。

上一轮历史进度（2026-11-30）：新增18项，16项按可见题意独立推导且未列待核，2项新增待核；赵礼峰复审存量1项，不重复计数。四册累计1012项，951项独立推导且未列待核，61项待原页核验（93.97%，非全书终审率）。
- 钱吉林：题167--174共8项；题168题干矩阵第二行末项为1、原解为-3，两种版本分别求核与秩，原页待核；题170循环基变换含一阶边界，题172、173完整分类参数。累计174项、159项独立推导、15项待核，7/26节完整阶段覆盖，第3章第3节部分重构，下一题175。正文 [656aeaa](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/656aeaaf2fb4c70efdfd2b4ce73ec7d56b4cbb42)，措辞 [c9b651e](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/c9b651ed5533c733e03f84beb69db9e86a85b85b)。
- 刘洪星：例1.25--1.29共5项，例1.26原整除符号损坏待核；例1.28用导数与四重根条件重证唯一七次多项式，完整反验。累计29例、26例独立推导、3例待核，下一例1.30。正文 [3b58e09](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/3b58e094179345d3a0e28facd98d163c8016b7c6)。
- 徐仲等：1.3.4最大公因式例1--5完成阶段重构，逐步核验欧几里得算法、Bézout系数、首一化及零因子边界，未新增待核。累计33例、31例独立推导、2例待核，下一专题1.3.5。正文 [f5a4c65](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f5a4c65f459d21c9e49aa7c43d121152fcdda88e)。
- 赵礼峰：回查5.2-13原识别题干，原命题逆向错误；补充迹为1的正定测试矩阵所给迹下确界恰为最小特征值的证明，区分逐点严格正和统一正下界。保留原页待核；776项、735项独立推导、41项待核不变。提交 [eb0a4c6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/eb0a4c64a1a688bdae1240409517a53b9238ed52)。
- 实际运行SymPy精确断言170项（钱48、刘50、徐57、赵15），全部通过。四册代表性段落与公式合成ctexart样稿，实际XeLaTeX双遍编译2页，两页均已目视检查，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；PDF文本提取384个汉字、无替换字符。有限精确算例不代替一般证明。样稿非四册完整正文，当前环境kpsewhich仍找不到elegantbook.cls，正式ElegantBook全稿编译未验证。原始source.md不改，无新增零散文件。

上一轮历史进度（2026-11-30）：新增18项，16项按可见题意独立推导且未列待核，2项新增待核；另复核赵礼峰存量1项，不重复计数。四册累计994项，935项独立推导且未列待核，59项待原页核验（94.06%，非全书终审率）。
- 钱吉林：题161--166共6项，题162因原识别稿两个矩阵维数冲突按可乘维数条件重证，保留待核；题166原归纳论证对象不同，改用 Eisenstein 判别法，题163纠正特解维数，题164补齐循环边界，题165区分行空间与列空间。累计166项，152项独立推导，14项待核。根据原书分节，第三章第1、2节分别覆盖97--130、131--166，均完成阶段性重构；完整章节覆盖7/26（26.92%），第3节只建立框架，不计为完成。下一题167。正文提交 [7f1e65a](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/7f1e65a043d2136f93107e267aa6850432f615a2)，章节统计校正 [9748001](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/97480011f6fc258d3f8c43a018dd66ea99feced1)。
- 刘洪星：例1.19--1.24共6项，全部按可见题意重证，未新增待核；第三专题完成，因式分解与重因式相邻专题合并重构。累计24例，22例独立推导，2例待核。下一专题多项式函数。提交 [0a64b09](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/0a64b092d18095918c1cf1a60e6648af8190a51e)。
- 徐仲等：1.3.3例12--17共6项，例12整除符号损坏，按完整证明恢复并待原页核验；例13与例7重复，保留原编号并交叉引用，例17用不可约因子重数比较修复错误。1.3.3共17例完成阶段重构。累计28例，26例独立推导，2例待核；下一专题1.3.4。提交 [089faa2](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/089faa2b49e073fc4e4a1c48096139705c2eeaf7)。
- 赵礼峰：回查1.1-3附录答案，确认其支持余式关系，补全条件性恢复命题的逆向证明，原始题干仍不能唯一确定，待核保留。累计776项、735项独立推导、41项待核不变。提交 [7998617](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/799861728c73a56d2e081329f83a1a79a2c103d5)。
- 本轮实际运行SymPy精确断言197项（钱37、刘96、徐50、赵14），全部通过。四册代表性公式和中文说明合成ctexart兼容样稿，实际XeLaTeX双遍编译2页，日志未见Overfull、Underfull、Missing character、Undefined control sequence及TeX错误，两页均已视觉检查，文本提取336个汉字、无替换字符。有限算例不代替一般证明。该样稿并非四册完整正文；本地kpsewhich仍未找到elegantbook.cls，正式ElegantBook全稿尚未验证。原始source.md未改，不新增零散文件。

上一轮历史进度（2026-11-30）：四册中文教辅继续从现有断点推进，新增26项（钱吉林10、刘洪星5、徐仲11），24项按可见题意独立推导且未列待核，2项新增待核；赵礼峰复审2处存量题，不重复计数。四册累计976项，其中919项独立推导且未列待核，57项待原页核验（94.16%，仅为已重构项目比例）。
- 钱吉林：题151--160；题152原题干截断，恢复命题并待核。修正151消元系数、154负号、156矩阵维数及158不满列秩的错误推论；157、159精确回代。本册160项，147项独立推导，13项待核。下一题161。正文提交 [b6f3375](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/b6f3375c1a6f97e4384147b7c43c543ef4b5c77a)。
- 刘洪星：第三专题例1.14--1.18。1.14改用欧几里得算法消除负指数漏洞；1.15补全Bézout系数次数界及唯一性；1.17正次数条件待原页核实。本册18例，16例独立推导，2例待核。下一例1.19。正文提交 [317cdf8](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/317cdf82ae868a03adaef4597827c879f1eb7ba3)。
- 徐仲等：1.3.3例1--11；商余式、Taylor展开、参数整除、商环可逆性及同余均逐题重证，未新增待核。本册22例，21例独立推导，1例待核。下一例1.3.3-12。正文提交 [5e4fc1d](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/5e4fc1d3a71203f4eaba8dd7cb72b69c606accea)。
- 赵礼峰：复查9.1-8量词及9.2例5。前者保留原页待核；后者将限制型非退化由误写的必要条件改为充分条件，给出精确充要条件$F(\xi)\in F(W)$。累计776项、735项独立推导、41项待核不变。提交 [f1b3b69](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/f1b3b6916cdf2287aa7eadf72b2b6d4e1e8ed57b)。
- 本轮实际执行SymPy精确断言390项（钱46、刘213、徐69、赵62），全部通过；首次测试因整数环最大公因式未首一化而失败，改用QQ上的首一最大公因式后重跑通过。有限算例不代替一般证明。四册代表性公式与中文段落合成ctexart兼容样稿，实际XeLaTeX双遍编译2页，日志未见Overfull、Underfull、Missing character、Undefined control sequence或TeX错误；两页均已视觉检查，文本提取247个汉字、无替代字符。仅为代表性样稿，不是四册全文；当前环境缺少elegantbook.cls，正式全书构建仍待验证。原始source.md未改动，未新增零散文件。

上一轮历史进度（2026-11-30）：四册中文教辅同步推进，累计重构950项，其中895项已按可见题意独立推导且未列待核，55项待原页核验（94.21%；局部核验比例不等于全书终审率）。
1）钱吉林《高等代数题解精粹》第2版续做题121--150，共30项；28项独立推导、2项待核（题140缺$r\ge2$边界、题150题干截断）。本册累计150项，138项通过、12项待核。SymPy实际运行307项精确断言全部通过；ctexart关键公式样稿XeLaTeX双遍2页通过并目视检查。修正题127复数零空间论证、题129有限交点条件、题137交替符号、题144参数符号、题146系数下标等。正文提交 [125c75b](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/125c75bef933357ab940618571adab0eb96bee38)，下一题151。
2）刘洪星《考研高等代数辅导》完成第一章第二专题“多项式的带余除法与整除”例1.5--1.13，共9题；8题独立推导，例1.9因插值节点是否两两不同待原页确认。本册累计13题，12题通过、1题待核。SymPy实际运行331项精确断言全部通过；ctexbook代表性样稿XeLaTeX双遍1页通过，日志无溢出、缺字及TeX错误并已目视检查。重要勘误：原例1.8的$(x^2-1)/2$并非对所有整数取整数值，已改为$x(x-1)/2$；补足例1.13最小次数证明。正文提交 [019dcd3](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/019dcd3253d82811381ced843c458d3597bc8b36)，例1.8勘误 [bb38c4d](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/bb38c4dcc12416a1b375eae0340d7aa106fa3470)，下一专题为最大公因式、互素与最小公倍式。
3）徐仲等《高等代数考研教案》第3版完成第一章1.3.2“一元多项式的概念”8例；7例独立推导，例3因原稿“$8x$”与后续参数$q$冲突待原页核验。本册累计11例，10例通过、1例待核。SymPy实际运行144项符号/精确断言全部通过；ctexbook代表性样稿XeLaTeX双遍1页通过并完成视觉检查。修正次数乘积公式、补足实系数平方和证明、递推系数和及复合多项式方程的完整分类。正文提交 [6fc9063](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/6fc9063595aa03c5ee3dcf779f25be877b35346d)，分类措辞修订 [5e83a19](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/5e83a1901d0db5e6b473913087719e4da817773f)，下一专题1.3.3带余除法及整除。
4）赵礼峰《高等代数解题法》正文目录27/27节已覆盖，当前转入全书终审，不再为凑数量新增零散题；累计776项，735项独立推导、41项待核。本轮依据原始讲义明确第9.2习题1的左根基定义与有限维上下文，将其移出待核；例9.2例5原题未写“非零”，但后续习题使用非零加强结论，仍待原页核验。提交 [e9189b6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/e9189b6405f94534cfe10175164095118fbd0d29)。继续逐项核对原页、统一数学符号和定理条件，随后进行正式ElegantBook构建及PDF逐页验收。
本轮钱吉林、刘洪星、徐仲三册的兼容样稿均实际双遍XeLaTeX编译，合计4页；另对赵礼峰第9.2节新勘误片段双遍编译1页。四册样稿均完成文本提取及视觉抽检；这不代表四册全文或仓库正式ElegantBook全稿编译。当前环境未安装elegantbook.cls，正式全稿构建未验证。原始source.md保持不变，不重复录入，不增加零散文件。

上轮记录（第2.1节历史基线）：赵礼峰《高等代数解题法》已完成第1章四节及第2.1节，原目录27个编号节中5/27=18.52%阶段性重构覆盖。累计42例78道编号习题共120项，116项按可见题意独立推导，4项缺损仅给条件性解答（1.1-3、1.3-7、1.4-4、2.1-8）；1.3-10求值位置及2.1-2小题标号待原页核验。本轮新增17例11道编号习题，习题含24个小问（单问题按1计），不重复累计小问。重点修复例2.1-5求和误写、例12乘积漏指标、例17递推下标、奇异参数公式，并保留习题8阶数矛盾。实际执行SymPy 33组独立精确验证（含小阶数代入与符号运算），全部通过；以本节10组代表性公式和中文说明用ctexbook执行XeLaTeX两遍，生成1页，日志无Overfull、Missing character、Undefined control sequence及TeX错误。实际测试不等于全稿或正式ElegantBook构建；本地kpsewhich未找到elegantbook.cls。正文提交 [37a991a](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/37a991a77e51f2b3e8697455526c75d7e7e094df)，下一断点2.2节矩阵行列式。原稿未改动，无重复归档。上轮台账撤销无可追溯执行证据的复算及编译表述，本次仅统计已实际运行的检查。


新增四册高代考研教辅：全库36个目录，历史32册有部分数学核查记录；本批4册各抽核1题/例，累计36/36至少有局部数学核查，0册无任何数学核查记录。全书严格终审、正式 ElegantBook 编译及PDF逐页视觉验收尚无统一闭合证据，36册待确认；本批4册均未完成全书正文重构及正式 ElegantBook 全稿编译；现已全部建立唯一 main.tex，原 source.md 均保留为底本。逐题终审完成率不得用局部专题抽核冒充。以下32册记录为入库前历史基线。

按书籍目录计数（丘维声上下册合为一个目录；中文整理的外文原著仍按现有目录计），结合历史台账及主源码的校勘、精确复算、逐题复审记录：32/32个目录至少已有部分实质数学核查，尚未找到实质数学核查记录的目录数由1降为0。此口径包含局部数学核查，不意味着32册全书逐题终审；全册严格验收（原件、数学、正式编译、PDF逐页视觉核验）仍无统一闭合证据，待确认32册。历史成果不重复累加。

本轮李尚志《线性代数（数学专业用）》在原目录建立唯一 main.tex，保留6份 Markdown 原稿；完成第1章与第2章至2.2节（1.0--1.3、2.0--2.2共7节，九章原稿共70个编号节，现稿阶段性重构覆盖7/70=10%，不等于原书逐字覆盖）。习题1.1--1.3共11道编号大题，2.1--2.2共16道，累计27道；本轮现有五组习题27/27详解，原件全书题数分母待核。原识别稿习题1.2第1题小题错位、1.1第2题集合符号及2.1第6题扩充数域符号待原页核定。正文提交 [66361de](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/66361de59888dd3b833a9d3f402cc00d014d24cd)、[16da3f6](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/16da3f6ffe77c998b0849a5f9b5c4e20d96c6baa)、[28e0cc3](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/commit/28e0cc334690058f5637aceaa8bbd84827b4f6cb)。独立符号运算复算参数方程、四组数值方程、线性关系与秩；ctexbook代表性片段初次XeLaTeX编译发现53.74095pt横向溢出，已拆分长公式并复编两遍通过（1页，无Overfull及Missing character）；不是正式ElegantBook全书编译。首次[远端运行](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/actions/runs/46337752474)在select任务失败，编译任务跳过，日志404，具体原因尚未确认。下一断点2.3节子空间。仅新增唯一必要主入口，不增加零散文件或重复归档。

## 新增四册 Markdown 原稿入库（2026-11-30）

九份上传分卷按书名、封面和CIP分界无损合并，每册仅保留一个 source.md。下表原稿区段使用本次上传文件名的页段标识与1起始的行号；分卷之间以换行连接，保留原识别文本、LaTeX公式及原图链接。原始MD区段全覆盖不等于原PDF全页完整。外链图像未下载验真；最后一册在“且”处截断，禁止补写未经原页证实的内容。正文、封面及来源尾注不作静默删改。

| 书目 | 原稿区段 | Git blob SHA（与本次上传区段合并内容一致） |
| --- | --- | --- |
| 赵礼峰，2004年 | 1–200全卷；201–400第1–5187行 | `d4ac3cc1c99417256b458f8eb3c45baae33dbf44` |
| 钱吉林，第2版，2010年 | 201–400第5188行起；401–600、601–800全卷；801–1000第1–2590行 | `a2a502afd99d4ffabbd81d6063526ae6abbda400` |
| 刘洪星，2013年 | 801–1000第2591行起；1001–1200第1–7822行 | `e58eb6ec50fb76b5af2daca206f2b5bde24da61c` |
| 徐仲等，第3版，2020年 | 1001–1200第7823行起；1201–1400、1401–1600、1601全卷 | `7462d35113386ea5be4f3118fd397230f0abe93d` |

初步数学抽核（每册一处，独立复算或论证，不修改原稿）：

- 赵礼峰习题7.5第1题：由特征值−2与迹得 $y=-2, x=0$；按特征值−1、2、−2顺序取列向量 $(0,-2,1)^T,(0,1,1)^T,(-1,0,1)^T$，组成可逆矩阵 $P$，满足 $AP=PB$。
- 钱吉林经典题解98：精确复算系数行列式为−42，第三列替换行列式为−84，$z=2$；完整解为 $(1,-1,2)$，原结论正确。
- 刘洪星例5.26：实对称矩阵正交对角化后，单位向量的二次型为特征值以非负平方坐标作权重的加权平均，最大值为最大特征值；取等当且仅当单位向量属于最大特征值的特征子空间，原结论成立。
- 徐仲等第1章例13：原“相同的根集”若指复根则不成立，取 $f_1=x^2,f_2=x,d=x$，$f=x(x+i)$ 另有根 $-i$。若限定实根，原证明中实部和虚部分离的论证成立；需核对原PDF的根域表述，后续重构明确实根限制。

入库阶段完成MD入库、区段完整性校验和4处数学抽核；四册均已建立唯一 main.tex 并开始正文重构，具体进度见上方队列表。四册均未完成正式 ElegantBook 全稿编译和 PDF 逐页视觉终验。四册均按中文考研教辅优先处理。不得将抽核计为全书终审完成。

## 维护规范

- 书籍目录使用小写英文及连字符；每册正文入口统一 main.tex。必要的提示册、源稿分卷及原始题面保留辅助文件。
- 源稿覆盖与数学终审、正式编译、PDF 视觉验收分别记录；新增四册高等代数教辅的上传 MD 区段已覆盖，原书缺损题面仍待核实，不标为无错漏定稿。
- 本次目录整理沿用 main 分支实际最新源码及现存 PDF，不修改数学正文。历史台账原样留存，新增进度宜写入相应书籍目录或历史台账，不再堆积于首页。
- 原书资料为学习整理，保留原作者署名及访问限制。
