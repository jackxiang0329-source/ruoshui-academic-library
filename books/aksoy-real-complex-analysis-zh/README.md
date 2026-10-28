# 《实分析与复分析基础》中文翻译工程

原书：Asuman Güven Aksoy, *Fundamentals of Real and Complex Analysis*, Springer, 2024，DOI [10.1007/978-3-031-54831-4](https://doi.org/10.1007/978-3-031-54831-4)。

## 翻译目标

对原著（402 个 PDF 物理页）逐页逐段翻译，涵盖卷首、正文三章、全部定理及证明、例题、习题、附录、参考文献和索引。保留原书编号与交叉引用；数学疑误以单独可追溯的【译校注】说明；全书最终采用中国大陆简体数学术语和 XeLaTeX 排版。工作仓库为私有仓库，避免直接公开传播受版权保护的完整译稿。

## 当前进度

截至 2026-10-24，**八批中文 LaTeX 源码初译全部完成**：原书正文第 1—382 页、作者简介、56条参考文献和288条中文索引词条（到原版印刷第394页）。下一阶段：独立数学终审、全部插图审校、XeLaTeX 三轮复编及完整 PDF 校对。详细状态见 [PROGRESS.md](PROGRESS.md)。

## 主文件与模块

- `aksoy_main.tex`：全书唯一主文件，依次通过 `\input` 接入各节。
- `aksoy_p15_20.tex`、`aksoy_exercises_p20_23.tex`、`aksoy_p23_27.tex`：前期续译。
- `aksoy_p27_31.tex` 至 `aksoy_p69_72.tex`：八批计划的第 1 批源码（10 个模块）。
- `aksoy_p73_76.tex` 至 `aksoy_p113_118.tex`：第 2/8 批源码（9 个模块）。
- `aksoy_p119_125.tex`、`aksoy_p126_133.tex`、`aksoy_p134_139.tex`、`aksoy_p139_147.tex`、`aksoy_p148_155.tex`、`aksoy_p155_161.tex`、`aksoy_p162_164.tex`：第 3/8 批源码（7 个模块）。
- `aksoy_p165_173.tex`、`aksoy_p173_182.tex`、`aksoy_p183_191.tex`、`aksoy_p191_199.tex`、`aksoy_p199_203.tex`、`aksoy_p204_210.tex`：第 4/8 批源码（6 个模块）。
- `aksoy_p211_214.tex` 至 `aksoy_p249_256.tex`：第 5/8 批源码（6 个模块）。
- `aksoy_p257_264.tex`、`aksoy_p265_271.tex`、`aksoy_p272_276.tex`、`aksoy_p277_282.tex`、`aksoy_p283_293.tex`、`aksoy_p294_302.tex`：第 6/8 批源码（6 个模块）。
- `aksoy_p303_310.tex`、`aksoy_p311_314.tex`、`aksoy_p315_322.tex`、`aksoy_p323_331.tex`、`aksoy_p332_338.tex`、`aksoy_p339_343.tex`、`aksoy_p344_348.tex`：第 7/8 批源码（7 个模块）。
- `aksoy_p349_358.tex`、`aksoy_p359_365.tex`、`aksoy_p366_372.tex`、`aksoy_p373_375.tex`、`aksoy_p376_382.tex`：第 8/8 批正文源码（5 个模块）。
- `aksoy_backmatter_author_bibliography.tex`：书末作者简介与原文编号[1]—[56]参考文献。
- `aksoy_index_cn.tex`：全书中文术语索引（288项，保留英文原书印刷页码）。
- `ERRATA.md`：原书数学疑误核验和译校记录。
- `QUALITY_AUDIT_ROUND01.md`：初译后第一轮严格质检的可追溯结论、数学复算、自动构建结果和未决问题。
- `QUALITY_AUDIT_ROUND02.md`：第二轮第359页习题复核、第3.4节复三角方程、科贝函数插图的源码重绘与可重复测试。
- `QUALITY_AUDIT_SIXPASS.md`：全书新一轮六阶段严格质检范围、逐轮数学与编译验收门槛。
- [QUALITY_AUDIT_PASS01_OF06.md](QUALITY_AUDIT_SIXPASS_ARCHIVE.md#six-pass-01)：第1/6轮（原书第1—66页）逐项源稿修复、回归验证、插图及质量边界。
- [QUALITY_AUDIT_PASS02_OF06.md](QUALITY_AUDIT_SIXPASS_ARCHIVE.md#six-pass-02)：第2/6轮（第67—132页）拓扑、反函数定理、黎曼积分及度量空间的直接修订与质检结论。
- [QUALITY_AUDIT_PASS03_OF06.md](QUALITY_AUDIT_SIXPASS_ARCHIVE.md#six-pass-03)：第3/6轮（第133—198页）完整的数学定点审校、历史勘误闭环、1908项检验及图2.5独立XeLaTeX验收记录。
- [QUALITY_AUDIT_PASS04_OF06.md](QUALITY_AUDIT_SIXPASS_ARCHIVE.md#six-pass-04)：第4/6轮（第199—264页）数学与定义修订、1753项回归及图2.21—2.27补绘验收记录。
- [QUALITY_AUDIT_PASS05_OF06.md](QUALITY_AUDIT_SIXPASS_ARCHIVE.md#six-pass-05)：**第5/6轮正在进行**（原书265—330页），先记录DCT、勒贝格习题和常值定理证明补全，后续按小时推进。
- `qa_sixpass_05.py`：第5/6轮已执行的592项针对性数学回归检查。
- `qa_sixpass_04.py`：第4/6轮可复现的1753项精确与数值核验程序。
- `qa_sixpass_03.py`：第3/6轮可重复运行的1908项精确数学检查。
- `qa_sixpass_02.py`：第2/6轮133项可重复数学回归测试。
- `qa_sixpass_01.py`：六轮质检第1轮的独立Python数学回归检查。
- `qa_complex_math.py`：13项复分析公式的SymPy及高精度数值回归测试。
- `build_aksoy.sh`：检查61个源文件并执行三轮XeLaTeX的独立构建脚本（尚未宣称通过）。
- `FIGURE_QA.md`：原书123幅插图的逐图数学与版式核验清单。
- `TERMS.csv`：中英数学术语对照。
- `PROGRESS.md`：八批页码范围、状态与下次断点。
- `build.sh`：基础 XeLaTeX 编译脚本。

## 八轮后构建专项 M-12（2026-10-25）

已从GitHub逐份回读工程内**114份TeX源码**，对文件内环境配对和显式嵌套输入目标作静态检查，未发现缺失引用；这一结果不等于整书编译通过。本地对主稿采用的ctexbook、Noto CJK、Liberation Serif、TikZ等核心编译组件作了**真实的单页XeLaTeX冒烟编译**，通过并成功渲染。GitHub历史CI失败有作业执行步骤为0的情况，不能据此判断TeX正文错误。

已新增递归预检脚本`qa_post8_build_gate12.js`，并接入`build_aksoy.sh`以及手动触发的`.github/workflows/aksoy-xelatex.yml`。详见[第12阶段构建报告](QUALITY_POST8_BUILD_GATE12.md)。**整书三轮XeLaTeX和中文版PDF视觉验收仍未通过，不能宣称成书。**

## 编译

先执行递归构建前置检查（建议Node.js 22）：

```bash
cd '图书翻译/实分析与复分析基础【Aksoy】'
node qa_post8_build_gate12.js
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

**术语：** TERMS.csv 已规范“共形映射”“共形等价”等术语，并扩充普朗歇雷尔、帕塞瓦尔、勒贝格点等22条；第3.5节正文统一“共形映射（亦称保角映射）”。详细规范参见 [PUBLICATION_STYLE.md](PUBLICATION_STYLE.md)。

**语言与草稿清理：** 已直接清除多个正文证明中的“M-07”“第几轮补证”“译稿已改正”等内部流程用语；正式读者版不显示原书页码边注和历史译校记录。新增 [qa_publication_gate13.js](qa_publication_gate13.js)，并接入 GitHub Actions 以诊断剩余可见草稿用语。未经逐章人工审稿与该脚本严格零告警，不能称全书已完成中文语言终校。具体实改证据和未验收事项见 [QUALITY_PUBLICATION_PASS01.md](QUALITY_PUBLICATION_PASSES_ARCHIVE.md#publication-1)。

**仍未完成的出版门禁：** 全书逐句英汉校核、必要数学译者注的正式改写、中文索引页码重建、全书XeLaTeX三轮实编译、公式/插图/分页视觉终验、正式翻译出版权利确认。


## 出版级封面、术语及中文编辑标准（2026-10-26）

封面是**直接用XeLaTeX/TikZ绘制的矢量封面**，源码为`aksoy_cover.tex`（不依赖外部生成图片）。全书统一中英文术语见`TERMS.csv`，编辑语言、标点、定理条件、字号版式与草稿用语清理标准见`PUBLICATION_EDITORIAL_STANDARD.md`。出版稿质量检查：`node qa_publication_gate13.js --strict`、`node qa_terminology_publication.js --strict`，并运行`node qa_post8_build_gate12.js`检查TeX依赖。三项均已接入`build_aksoy.sh`及GitHub Actions构建流程。详细完成范围和剩余工作见[QUALITY_PUBLICATION_EDITORIAL_20261026.md](QUALITY_PUBLICATION_PASSES_ARCHIVE.md#publication-5)。

注意：**完成封面矢量源稿、发布标准和严格预检门槛，不代表全书文字/术语/排版已经最终逐页审校通过。** 完整XeLaTeX三轮编译及PDF审查仍须以实际日志和终版PDF为准。
