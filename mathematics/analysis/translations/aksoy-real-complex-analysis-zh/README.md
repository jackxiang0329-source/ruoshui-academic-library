# 《实分析与复分析基础》中文翻译工程

[LaTeX 主稿](main.tex) · [录入进度](progress.md) · [勘误](ERRATA.md) · [质检档案](qa/)

> **2026-10-29 出版规范归档**：原 `PUBLICATION_EDITORIAL_STANDARD.md`、`PUBLICATION_STYLE.md` 和 `PUBLICATION_STYLE_GUIDE.md` 三份文件无损合订至 [`qa/reports/PUBLICATION_STANDARDS_ARCHIVE.md`](qa/reports/PUBLICATION_STANDARDS_ARCHIVE.md)；三节原 Git Blob SHA/字节长度可验证，仍可按原名称检索其历史版本。内容与数学质检标准未改变。


原书：Asuman Güven Aksoy, *Fundamentals of Real and Complex Analysis*, Springer, 2024，DOI [10.1007/978-3-031-54831-4](https://doi.org/10.1007/978-3-031-54831-4)。

## 翻译目标

对原著（402 个 PDF 物理页）逐页逐段翻译，涵盖卷首、正文三章、全部定理及证明、例题、习题、附录、参考文献和索引。保留原书编号与交叉引用；数学疑误以单独可追溯的【译校注】说明；全书最终采用中国大陆简体数学术语和 XeLaTeX 排版。工作仓库为私有仓库，避免直接公开传播受版权保护的完整译稿。

## 当前进度

截至 2026-10-24，**八批中文 LaTeX 源码初译全部完成**：原书正文第 1—382 页、作者简介、56条参考文献和288条中文索引词条（到原版印刷第394页）。下一阶段：独立数学终审、全部插图审校、XeLaTeX 三轮复编及完整 PDF 校对。详细状态见 [progress.md](progress.md)。

## 当前 TeX 模块（2026-10-28 归并）

- **唯一主入口**：`aksoy_main.tex`（根目录 `main.tex` 为调用入口）。
- **九份连续正文**：`aksoy_body_pp015_027.tex`、`aksoy_body_pp027_072.tex`、`aksoy_body_pp073_118.tex`、`aksoy_body_pp119_164.tex`、`aksoy_body_pp165_210.tex`、`aksoy_body_pp211_256.tex`、`aksoy_body_pp257_302.tex`、`aksoy_body_pp303_348.tex`、`aksoy_body_pp349_382.tex`；主稿第1—14页原有内容仍在 `aksoy_main.tex`。
- **独立保留**：TikZ 图稿、数学证明补充与解答、纯矢量封面、出版样式、合订后的书末作者／文献／中文索引，不盲目混合。
- **精确来源台账**：`qa/scripts/qa_aksoy_merge_manifest.json` 记录59份历史 TeX 的原 Git blob SHA-1 与字节大小；合并正文中的 `BEGIN/END ORIGINAL` 标记可逐段还原。
- **静态质检**：`node qa/scripts/qa_aksoy_consolidation.js` 校验原始哈希、顺序、嵌套 `\input` 和主入口；旧QA由 `qa/scripts/qa_aksoy_merged_sources.js` 在测试时读取原段，不影响 XeLaTeX。
- 原有校勘报告中 `aksoy_p*.tex` 等旧文件名是历史定位，不再是物理源码路径；后续改动应在新合订稿的对应段落内进行。

- `ERRATA.md`：原书数学疑误核验和译校记录。
- [QUALITY_AUDIT_ROUND01.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#initial-round-1)：初译后第一轮严格质检的可追溯结论、数学复算、自动构建结果和未决问题。
- [QUALITY_AUDIT_ROUND02.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#initial-round-2)：第二轮第359页习题复核、第3.4节复三角方程、科贝函数插图的源码重绘与可重复测试。
- `qa/reports/QUALITY_AUDIT_SIXPASS.md`：全书新一轮六阶段严格质检范围、逐轮数学与编译验收门槛。
- [QUALITY_AUDIT_PASS01_OF06.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#six-pass-01)：第1/6轮（原书第1—66页）逐项源稿修复、回归验证、插图及质量边界。
- [QUALITY_AUDIT_PASS02_OF06.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#six-pass-02)：第2/6轮（第67—132页）拓扑、反函数定理、黎曼积分及度量空间的直接修订与质检结论。
- [QUALITY_AUDIT_PASS03_OF06.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#six-pass-03)：第3/6轮（第133—198页）完整的数学定点审校、历史勘误闭环、1908项检验及图2.5独立XeLaTeX验收记录。
- [QUALITY_AUDIT_PASS04_OF06.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#six-pass-04)：第4/6轮（第199—264页）数学与定义修订、1753项回归及图2.21—2.27补绘验收记录。
- [QUALITY_AUDIT_PASS05_OF06.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#six-pass-05)：**第5/6轮正在进行**（原书265—330页），先记录DCT、勒贝格习题和常值定理证明补全，后续按小时推进。
- `qa_sixpass_05.py`：第5/6轮已执行的592项针对性数学回归检查。
- `qa_sixpass_04.py`：第4/6轮可复现的1753项精确与数值核验程序。
- `qa_sixpass_03.py`：第3/6轮可重复运行的1908项精确数学检查。
- `qa_sixpass_02.py`：第2/6轮133项可重复数学回归测试。
- `qa_sixpass_01.py`：六轮质检第1轮的独立Python数学回归检查。
- `qa/scripts/qa_complex_math.py`：13项复分析公式的SymPy及高精度数值回归测试。
- `build_aksoy.sh`：检查61个源文件并执行三轮XeLaTeX的独立构建脚本（尚未宣称通过）。
- `qa/reports/FIGURE_QA.md`：原书123幅插图的逐图数学与版式核验清单。
- `TERMS.csv`：中英数学术语对照。
- `progress.md`：八批页码范围、状态与下次断点。
- `build.sh`：基础 XeLaTeX 编译脚本。

## 八轮后构建专项 M-12（2026-10-25）

已从GitHub逐份回读工程内**114份TeX源码**，对文件内环境配对和显式嵌套输入目标作静态检查，未发现缺失引用；这一结果不等于整书编译通过。本地对主稿采用的ctexbook、Noto CJK、Liberation Serif、TikZ等核心编译组件作了**真实的单页XeLaTeX冒烟编译**，通过并成功渲染。GitHub历史CI失败有作业执行步骤为0的情况，不能据此判断TeX正文错误。

已新增递归预检脚本`qa/scripts/qa_post8_build_gate12.js`，并接入`build_aksoy.sh`以及手动触发的`.github/workflows/aksoy-xelatex.yml`。详见[第12阶段构建报告](qa/reports/QUALITY_POST8_BUILD_GATE12.md)。**整书三轮XeLaTeX和中文版PDF视觉验收仍未通过，不能宣称成书。**

## 编译

先执行递归构建前置检查（建议Node.js 22）：

```bash
cd '图书翻译/实分析与复分析基础【Aksoy】'
node qa/scripts/qa_post8_build_gate12.js
```


将上述全部 `.tex` 文件下载到同一目录，安装 XeLaTeX、ctex、amsmath、TikZ 和 Noto CJK 字体。运行：

```bash
bash build.sh
```

也可手动三轮 XeLaTeX：

```bash
xelatex -interaction=nonstopmode -halt-on-error aksoy_main.tex
xelatex -interaction=nonstopmode -halt-on-error aksoy_main.tex
xelatex -interaction=nonstopmode -halt-on-error aksoy_main.tex
```

**质检状态说明：** 第 1/8—8/8 批源码模块均已入库；第 8 批7个新增文件通过了基础环境配对及数学定界符静态检查。当前仓库的整部 LaTeX 源码 **尚未经独立三轮 XeLaTeX 复编及视觉校验**。可据此确认原书范围内的源码**初译已经完成**，但不能据此声称最终 PDF 或数学终审已经完成。

## 版权与勘误

原著版权归相关权利人所有。该项目用于用户提供的原始材料的研究与翻译工作；如需公开出版或传播，应事先取得必要授权。数学修订均通过【译校注】与勘误文件明确区分于原著原文。


## 中文出版整理（2026-10-26）

已将封面改为 **aksoy_cover.tex 纯 TikZ 矢量设计**，使用深蓝金色数学图形，无位图封面。该封面在独立双面 ctexbook/A4 测试中由 XeLaTeX 连续编译两遍，PDF 正常渲染、嵌入字体。主稿 aksoy_main.tex 已真正接入封面，并调整为统一双面版式、内外页边距、无颜色链接和 LaTeX 自动目录。

**术语：** TERMS.csv 已规范“共形映射”“共形等价”等术语，并扩充普朗歇雷尔、帕塞瓦尔、勒贝格点等22条；第3.5节正文统一“共形映射（亦称保角映射）”。详细规范参见 [出版术语与风格规范](qa/reports/PUBLICATION_STANDARDS_ARCHIVE.md#publication-style)。

**语言与草稿清理：** 已直接清除多个正文证明中的“M-07”“第几轮补证”“译稿已改正”等内部流程用语；正式读者版不显示原书页码边注和历史译校记录。新增 [qa_publication_gate13.js](qa/scripts/qa_publication_gate13.js)，并接入 GitHub Actions 以诊断剩余可见草稿用语。未经逐章人工审稿与该脚本严格零告警，不能称全书已完成中文语言终校。具体实改证据和未验收事项见 [QUALITY_PUBLICATION_PASS01.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#publication-1)。

**仍未完成的出版门禁：** 全书逐句英汉校核、必要数学译者注的正式改写、中文索引页码重建、全书XeLaTeX三轮实编译、公式/插图/分页视觉终验、正式翻译出版权利确认。


## 出版级封面、术语及中文编辑标准（2026-10-26）

封面是**直接用XeLaTeX/TikZ绘制的矢量封面**，源码为`aksoy_cover.tex`（不依赖外部生成图片）。全书统一中英文术语见`TERMS.csv`，编辑语言、标点、定理条件、字号版式与草稿用语清理标准见`PUBLICATION_EDITORIAL_STANDARD.md`。出版稿质量检查：`node qa/scripts/qa_publication_gate13.js --strict`、`node qa/scripts/qa_terminology_publication.js --strict`，并运行`node qa/scripts/qa_post8_build_gate12.js`检查TeX依赖。三项均已接入`build_aksoy.sh`及GitHub Actions构建流程。详细完成范围和剩余工作见[QUALITY_PUBLICATION_EDITORIAL_20261026.md](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md#publication-5)。

注意：**完成封面矢量源稿、发布标准和严格预检门槛，不代表全书文字/术语/排版已经最终逐页审校通过。** 完整XeLaTeX三轮编译及PDF审查仍须以实际日志和终版PDF为准。

## 2026-10-28：书末资料无损合订

原 `aksoy_backmatter_author_bibliography.tex` 与 `aksoy_index_cn.tex` 按主稿先后次序无损合入 `aksoy_endmatter_author_bibliography_index.tex`，全书 TeX 68→67。作者简介、56条原著参考文献、索引的288词条及原始印刷页码均未改动，原Git SHA留存在合订源码和 `qa/scripts/qa_aksoy_merge_manifest.json`。既有59份正文历史源不变；构建与PDF成品仍未验收，本变更不撤销 `.migration-pending`。

## 2026-10-28：Plancherel／卷积专项复核

在现有 `aksoy_plancherel_l2_convolution_post8_gate11.tex` 补证 $f_p(x)=(1+|x|)^{-p}$（$1/2<p\le1$）属于 $L^2\setminus L^1$，而 $(f_p*f_p)(0)=2/(2p-1)$；用严格实例澄清 $L^2$ 卷积不能冒用 $L^1$ 逐点傅里叶积分。增强 `qa/scripts/qa_post8_math_gate11.js`：对高斯频域截断逆变换在空间积分其平方，并与独立频率尾部积分交叉校验；又以截断幂函数的解析原函数和独立 Simpson 数值积分相互检验。不改动59段SHA历史正文、图稿或合订书末；这仍不构成XeLaTeX或PDF终验。

## 2026-10-28：图3.16／3.19指数映射专项

图3.16严格遵循原译稿 `-\pi<t\le\pi` 的半开基本带：下端空心、上端实心，标出两端的共同指数像 `-e^a`，修正实部坐标 `a` 的位置。图3.19说明金色割线仅供后续对数黎曼曲面副本粘合使用，并非从完整指数像中删去该射线。现有第7轮脚本增加半开段、圆周和射线的数学数值检查。59段历史原始正文Git SHA均不变；中文图像编译与对原文视觉核验仍待完成。

## 2026-10-29：第3.5节习题1—9分段源码可逆合订

- 原 `aksoy_solutions_330_1_2.tex`、`aksoy_solutions_330.tex`、`aksoy_solutions_330_4_7.tex` 三个相邻 TeX 解答模块按原 `aksoy_body_pp303_348.tex` 的输入次序合为 `aksoy_solutions_330_combined.tex`。保留原始三份 Git blob SHA、UTF-8字节数与原文件的每一字节。
- 新增 `qa/scripts/qa_aksoy_problem330_bundle.js`，对3份历史原稿逐段重算 Git Blob SHA-1、检查顺序、旧文件清除及正文新输入；在 `build_aksoy.sh` 正式编译前运行。第3.5节其余习题源码及各轮数学与图稿 QA 均未改动。
- 本书 TeX **67→65份**，全仓 **582→580份**。该变动仅是源码无损整理；GitHub Actions 的真实执行、三轮XeLaTeX与PDF逐页视觉验收仍待取得证据，`.migration-pending` 门禁保持不变。


## 2026-10-29：历史初审Markdown无损合订

原首轮及第二轮报告的全部 UTF-8 原文已按原 Git Blob SHA 归档至 [初审两轮合订](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md)；两份独立旧 `.md` 文件已移除，原有QA归档校验扩展为32个SHA。数学审稿记录、日期、假设与旧结论未作删改；不将原有历史进度称为新一轮真实PDF验收。

## 2026-10-29：历史审计报告Markdown归一管理

原先5份按八轮、六轮、八轮后数学、出版编辑、首两轮分类的独立 `*_ARCHIVE.md` 合并为 [历史审计完整总卷](qa/reports/QUALITY_AUDIT_COMPLETE_ARCHIVE.md)；组内全部原文逐字保留，5份旧文档自身的Git Blob SHA及32份审计历史原报告的Git Blob SHA由 `qa/scripts/qa_verify_audit_archives.py` 双层校验。现行进度、勘误、402页台账与读者版规范继续独立，所有历史报告深链接锚点保持不变。此次属于归档整理，不构成数学、字体或整书XeLaTeX/PDF质量验收。


## 2026-10-29：第5轮后续十份数学回归脚本归并

第5轮历史专项脚本 `qa_sixpass_05b.py` 至 `qa_sixpass_05k.py` 已归并至 `qa/scripts/qa_sixpass_05_followups.py`。原十份独立源码全文、UTF-8 字节长度与 Git Blob SHA-1 保存在脚本可逆源码档案中。可使用 `python3 qa/scripts/qa_sixpass_05_followups.py --verify-only` 校验历史来源，`python3 qa/scripts/qa_sixpass_05_followups.py` 顺序执行全部十项，或 `python3 qa/scripts/qa_sixpass_05_followups.py i` 仅执行图形专项检查。原 `qa_sixpass_05.py` 主回归脚本及其他轮独立脚本保持原状。Git 历史可追溯十份旧文件名。未更改数学正文、TeX 或图稿；没有运行成功的数学回归与 XeLaTeX/PDF 验收证据时不得宣称通过。


### 2026-10-29 第六轮数学 QA 原样归档

三份 `qa_sixpass_06a.py`、`qa_sixpass_06b.py`、`qa_sixpass_06c.py` 的原始数学断言与计算程序完整保存于 `qa/scripts/qa_sixpass_06_archive.py`（3→1）。每份保留独立 Git Blob SHA-1、UTF-8字节数及原源码，执行前核验，采用三个独立Python子进程隔离 mpmath/SymPy 的数值精度及全局状态。`python3 qa/scripts/qa_sixpass_06_archive.py --verify-only` 只检查归档内容；在已安装 SymPy 和 mpmath 的环境下，`python3 qa/scripts/qa_sixpass_06_archive.py` 依序执行全部原测试，也可用原文件名参数单独执行。此归档不改变原题、源码内容、完整数学终审与PDF出版验收状态。


### 2026-10-29 前五轮数学 QA 无损归并（5→1）

`qa_sixpass_01.py`—`qa_sixpass_05.py` 的五份全部原始检查源码，已逐字归档为 `qa/scripts/qa_sixpass_01_05_archive.py`（净减4份实际Python文件）。保留逐项 Git blob SHA-1、原 UTF-8 字节数、历史文件名及全部数学断言；每个原程序在独立Python子进程中执行，避免SymPy/mpmath全局精度和变量污染。完整性预检 `python3 qa/scripts/qa_sixpass_01_05_archive.py --verify-only` 不需要数学库；在装有SymPy、mpmath的环境运行 `python3 qa/scripts/qa_sixpass_01_05_archive.py` 执行全部5轮，亦可传 `qa_sixpass_03.py` 等历史文件名单独执行。Aksoy TeX consolidation CI 增加前五轮、第五轮后续和第六轮原数学回归的SHA预检与实际程序入口，但必须等待有效Runner日志才能计为数学验收；正文、图表与出版社级PDF未被改动。

## 2026-11-30 正文整合

50份插图、证明、题解模块直接内联至六个既有正文区段，不新增正文文件或平行归档。原模块字节、名称和SHA由[原合订清单](qa/scripts/qa_aksoy_merge_manifest.json)及区段标记保留；历史检查兼容读取器支持原始模块和原正文还原。编译主入口不变，正式 XeLaTeX 与版面验收尚待重新执行。

### 阶段数学检查统一入口

M01—M11 原脚本已归入既有 `qa/scripts/LEGACY_QA.md`，原字节和 SHA 保留。执行 `node qa/scripts/qa_aksoy_merged_sources.js --run-all-gates` 或 `--run-gate 11`；旧文件名在历史记录中保留作为溯源标识。未重复数学质检，未实编译。
