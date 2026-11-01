# 《借助复数的积分：复分析初阶》中文译稿与校勘

原著：Aisling McCluskey、Brian McMaster，*Integration with Complex Numbers: A Primer on Complex Analysis*，Oxford University Press，2022。ISBN 978-0-19-284607-5（精装）/ 978-0-19-284643-3（平装）；DOI `10.1093/oso/9780192846075.001.0001`。

## 当前真实状态（2026-11-01）

**11 章主体、进一步阅读和索引的中文 LaTeX 初译已入库，完整 XeLaTeX 编译已通过；全书数学终审、原图复核和逐页出版级视觉校样仍未完成。** “八批完成”只表示按原书页码完成初译录入，不表示出版完成。

- 原始 PDF 共 283 页。已录入前置题献、前言及师生说明（PDF 6、8–11），第 1–11 章主体（PDF 14–264、266–279）、进一步阅读（280）、原著索引（282–283）；PDF 1、3、7、121、173、191、265、281 等留白/过渡页不应当作译文缺页。
- PDF 2、4–5 的书名和版权信息在 `main.tex` 重新编排，PDF 12–13 的英文目录改为中文自动目录；**尚未逐项完成原版与中文版前置资料的映射终审**。
- 全书按八批推进，批次的实际断点与源文件提交记录见 [progress.md](progress.md)。
- [quality-check.md](quality-check.md) 记录 Q1–Q6 质量门槛；[errata.md](errata.md) 记录原书/译稿的数学与排印疑点。**未通过的门槛不得标为完成。**

## 源文件结构

`main.tex` 为独立 XeLaTeX 入口，按原书顺序引入 `frontmatter/`、`chapters/`、`backmatter/` 中的中文可编辑 LaTeX 文件。图示使用 TikZ 初绘；部分图与原书尚不完全一致，不能视为出版级插图。

`backmatter/index-original-pages.tex` 保留**英文原书印刷页码**，另已新增 `backmatter/index-chinese-pages.tex`，收录153条按节定位索引项目、160处动态链接页码。它按**小节起始页**定位，不等于逐词精确的终版索引。

## 构建与验收

在本目录先做源码和已知数学勘误回归检查，再进行完整编译：

```bash
python3 scripts/check_sources.py
latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

若未安装 `latexmk`，可使用 `xelatex` 至少两轮，并检查日志与最终 PDF。构建通过后仍须逐页检查公式、图、字体、分页、目录与交叉引用。已在 GitHub Actions 中完成完整 XeLaTeX 编译、字体嵌入及 A4 纸张验证（见下方构建记录）。

## 数学终审的已确认重点

- §11.3.16（原 PDF 276）原书将围道积分直接认作洛朗系数，漏写 `1/(2πi)`；中文译稿已恢复归一化并给出反例检验（见 [errata.md](errata.md)）。
- §11.3.3（原 PDF 269）尖峰函数第二段原印 `2−n²x` 与面积结论冲突，现已在正文**明确标注译者修正**为 `2n−n²x`，同时保留原印及 SymPy 验算；§11.1.1 已增加 `0≠1` 的域公理译注；§11.3.6 已补足积分可积性前提和误差估计。
- 其他数学疑点、公式更正及其证据见勘误文件。逐句原文比对、全书公式独立核验、图表脚注复核和视觉验收仍待完成。

**权利说明：**原著版权与翻译权归相关权利人所有；本仓库的译稿仅供私人研究和校勘，未经授权不得公开出版或发行。

## 源码质量核验（2026-11-01）

- 已对整书主入口、前后置资料及章节 TeX 文件实施分组静态检查：所检文件的环境、未转义花括号、有效数学定界符没有发现失配。此检查不等于 XeLaTeX 实际编译。
- `scripts/check_sources.py` 是每次新增数学修订后需要执行的独立检查；GitHub 工作流已为本书添加调用。GitHub Runner 未成功启动时，这一步仍属于待执行状态。
- 对原 PDF 第269–271页的核查、尖峰函数修正和积分假设补足见 `errata.md` 与 `quality-check.md`。

## 首次整书成功构建（2026-11-01）

- 已核实 GitHub Actions [41273000958](https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41273000958) 执行结果为 **success**；`discover`、书目/入口检查、本书源码数学回归、`XeLaTeX build`、PDF A4/字体检查及私有 Artifact 上传均通过。
- 已从该运行的 `physics-mccluskey-mcmaster-integration-complex-pdf` Artifact（ID 13069988516）实际提取 `main.pdf`；中文版共 **196 页，A4**，下载需具有此私有仓库访问权限。该 Artifact 设置为保留14天，预计到2026-11-15；本聊天另提供独立下载的 PDF 文件。
- 本次构建证明完整译稿可以成功编译，**不意味着原书283页已完成逐段逐式逐图的出版级校样**。已对封面、目录、章节及索引等10页进行初步视觉抽查，未覆盖全部196页；书末原著索引仍使用英文原版印刷页码。

## 2026-11-01 中文索引新版

- GitHub Actions [41274194686](https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41274194686) 已成功执行源码检查、XeLaTeX 整书编译、A4/字体检查与 PDF 私有附件上传。
- 真实产物为**198页 A4**，最后四页分别为中文版主题导航和原著页码索引各两页；对四页索引进行了渲染检查，页眉正常。
- 解析新版 PDF **55,418个词块**，边界均未超出纸张范围；两页新版索引含**160条可点击内部导航链接**。此项是页面几何和局部索引视觉预检，**不是**全书逐式数学终审。
- 新增 `scripts/check_pdf_preflight.py` 和对应 GitHub Actions 步骤，供每次构建自动复核全部页面边界及索引存在性。
## 2026-11-01 续轮专项结果

- 已针对第8章最后一道习题造成的孤页作分页修复，并实际取得[完整构建成功的197页PDF](https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41275023081)；目录和两套索引随 XeLaTeX 编译更新。该文档仍是中文校勘版，**不是出版最终版**。
- 本书新增 [第5章全部9道习题独立数学质检](qc-ch05-exercises.md)，原著第118–120页的题目不变，独立推导另存。尤其第5(c)题须分别对称截断两个内部简单极点，其CPV为 log(3/16)。
- §7.6.5 关于围道积分独立性的原书引理已加严格的条件校勘和有效反例；原勘误反例中的逻辑问题亦已纠正。原著陈述及译者补正明确区分。
- 增加内页稀疏/孤页自动检查，和原有A4、字体嵌入、全文字边界、目录/索引检测合用，仍需逐页人工视觉终校。

- **2026-11-01 印前安全修正：** 首次缩成197页的PDF存在第131页正文贴底风险，已撤回强行扩页，改用局部列表间距。最终[GitHub Actions 41275618544](https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41275618544) 真实通过新的纸底40pt安全区与孤页检查。用户应使用该次产物（Artifact **13071137289**，197页A4），而不是较早的贴底版本。
## 数学质检档案（新增第6–8章）

以下为**不纳入初译正文的独立数学解答与检验**，便于下一轮按题回溯：
- [第6章§6.7第1–14题](qc-ch06-exercises-01-14.md)及[第15题(a)–(f)](qc-ch06-exercise15.md)，对应原PDF第148–151页；
- [第7章§7.7全部10题](qc-ch07-exercises.md)，对应原PDF第170–172页；
- [第8章§8.5第1–10题](qc-ch08-exercises-01-10.md)及[第11–15题](qc-ch08-exercises-11-15.md)，对应原PDF第187–190页。

当前本批新增共40道章末习题的独立数学复核；其论证在原著译文之外，**不冒充作者所附答案或出版社官方勘误**。新增 scripts/check_exercise_math.py 已接入私有GitHub Actions的数学回归步骤。正式出版仍需逐句、逐式、逐图终审和全书视觉校样。
