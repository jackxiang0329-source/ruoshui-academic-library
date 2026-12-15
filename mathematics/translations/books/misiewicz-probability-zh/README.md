# 《一学期概率论教程》中文 LaTeX 研读译稿

- 原书：*A One-Semester Course on Probability* — Jolanta Misiewicz（Springer Undergraduate Mathematics Series，2025）
- DOI：<https://doi.org/10.1007/978-3-031-86681-4>
- 原始依据：用户上传的英文 PDF，共 **210 个物理页**；原著正文第 1 页对应 PDF 第 13 页。
- GitHub 私有仓库：`jackxiang0329-source/ruoshui_math_tran` 的 `books/misiewicz-probability-zh/`。
- 结构：官方 **ElegantBook 4.7** 类文件（继承仓库的 `templates/elegantbook/`）、中文 A4、XeLaTeX、TikZ 矢量封面。
- 翻译原则：忠实于源文、保留原节次/定理/证明/习题/公式，数学符号一致；不擅自增删原著内容。重大误印以明确译校注或质量报告揭示。
- 版权：仅供私有研读，不包含原 PDF，不代表已取得公开翻译、出版、传播或商业许可。

## 六轮翻译路线

| 批次 | 预定范围 | 状态 |
|---|---|---|
| 1/6 | 卷首、前言、第 1 章、第 2 章 2.1—2.3 节及对应习题 | **已提交首译源码；远端编译未验** |
| 2/6 | 第 2 章 2.4—2.10 节、习题 51—144；第 3 章 3.1 节与习题 145—153 | **已提交首译源码；远端编译待验** |
| 3/6 | 第 3 章 3.2—3.7 节；第 4 章 4.1—4.5 节；习题 154—255 | **中文初译源码入库；PDF编译/图形终审待验** |
| 4/6 | 第5章5.1—5.4、第6章6.1—6.4，习题256—335 | **中文初译源码已入库；终审与PDF编译待验** |
| 5/6 | 第7章7.1—7.3、第8章8.1—8.4、习题336—375 | **中文初译源码已入库；数学终审及PDF编译待验** |
| 6/6 | 第9章作者选录的提示与答案、附录正态表、19条参考文献、142条原著页码索引；跨章差错台账 | **源码初译及书末资料已入库；数学复校及XeLaTeX/PDF验收未通过** |

> 实际断点以每批 `progress.md` 页码台账为准。六批约定的章节已完成**源码初译覆盖**；其中第9章只译作者确实提供的选择性提示。书内疑点与PDF编译仍未解决，详见质检台账。

## 文件

- `main.tex`：单一可编译入口及原著书目信息
- `elegantbook.cls`：直接复用本仓库 ElegantBook 4.7 模板版本
- `cover-design.tex`：完全由 TikZ 构成的矢量封面
- `chapters/frontmatter-combined.tex`：原著前言、致谢、声明及符号术语表，两份源稿 SHA 可追溯
- `chapters/ch01.tex`：第 1 章正文与习题 1—26（旧独立习题文件已并入本章）
- `chapters/ch02.tex`：第 2 章 2.1—2.10 节、习题 27—144；保留17个原分节标记
- `chapters/ch03.tex`：第 3 章随机变量、分布与独立性，习题 145—222
- `chapters/ch04.tex`：第 4 章数学期望及习题 223—255
- `chapters/ch05.tex`：第 5 章分位数、矩、相关、Copula与多元正态，习题 256—301
- `chapters/ch06.tex`：第 6 章特征函数、反演及弱收敛，习题 302—335
- `chapters/ch07.tex`：第 7 章大数定律、零一律及中心极限定理，习题 336—354
- `chapters/ch08.tex`：第 8 章测度扩张、Radon–Nikodym定理与条件期望，习题 355—375
- `chapters/ch09-hints.tex`：原著第 9 章选择性提示与答案；保留原六组分页标记
- `figures/copula-frame.tex`：依原著图5.1重绘的可编辑TikZ折线框架
- `chapters/appendix-references-combined.tex`：原著标准正态分布表及19条参考文献，两份源稿 SHA 可追溯
- `chapters/book-index.tex`：142条双语索引条目及原著印刷页码，**尚非中文版动态页码索引**
- `glossary.md`：重要专业术语译名
- `progress.md`：源页追踪、批次进展
- `quality-check.md`：原书差错疑点、未完成校验、下一步清单
- `.github/workflows/build-misiewicz-probability-zh.yml`：GitHub Actions 上的远端 XeLaTeX 构建

## GitHub 远端构建

在 GitHub Actions 中运行 `Misiewicz probability Chinese ElegantBook` 工作流，使用两遍 XeLaTeX 生成 PDF 预览构建物；本地无需生成交付文件。也可在已安装 TeX Live 的环境下进入此目录执行 `xelatex main.tex` 两次。**此前远端运行未能进入实际 XeLaTeX 执行阶段；每次源码提交的构建状态须以实际GitHub Actions日志为准，在真实成功前仍无已验收 PDF。**请以 Actions 实际作业日志为准，细节见 `quality-check.md`。

## 学术质量约束

数学定义、概率测度公理、有限/可列可加性、容斥、连续性以及已录入的 375 条习题题干必须逐式核对；原书的错误、不清晰题意和重复编号登记到 `quality-check.md`，译稿以显著说明标识。不补造作者未给出的习题答案。


## 六批完成后的验收边界

**源码覆盖完成，不等于译文逐字逐公式终审，也不等于PDF成功编译。**原书第9章只给选择性提示；既不能把未提示题目当作有标准解答，也不能把标有译校注的更正认作作者原版陈述。已知旧批次源文有多处数学问题，并且GitHub Actions此前重复失败且没有返回任何XeLaTeX执行步骤。尚须实际远端编译、逐页目视、数学终审和版权检查。最终是否能对外发布仍取决于权利人的许可。

## TeX 源码归并（2026-10-27）

全书第 1—8 章统一采用每章一个 `chXX.tex` 的规范命名，第 9 章提示为 `ch09-hints.tex`。原有各小节、练习和原著页码仍按主入口原顺序排列；合并界限以 `% --- BEGIN ORIGINAL ... ---` / `% --- END ORIGINAL ... ---` 记录，旧路径可由 `tools/check_translation.py` 回读并按原题号审计。书末正态表与参考文献保留独立文件。

原第 9 章 6 份按页拆分的提示/答案源码已合并至 `chapters/ch09-hints.tex`。原来的六组内容仍按主文件顺序存在，以 BEGIN/END ORIGINAL 注释标识，可从 Git 历史定位原文件；`tools/check_translation.py` 已同步检查此单一入口和六个分页标记。这是目录结构优化，不表示新一轮数学或 PDF 终审。

第2章原17个分片现统一在 `chapters/ch02.tex`，`tools/check_translation.py` 按原分节标记恢复逐节题号质检，继续要求题号1—375连续且无缺失。

## 2026-10-29：历史阶段审校Markdown总卷

原三份阶段档案（六轮、六轮后专项、出版审校）合为 [一份历史审校总卷](qa/complete-review-archive.md)，保留原档案的3份Git Blob SHA、内部19份报告Git Blob SHA、原日期和所有旧深链接锚点。`qa/source-archive-manifest.json` 与 `qa/verify_source_archive.py` 扩展为双层字节检查；现行进度、质量记录及术语表继续独立。此次仅归并历史文件，不代表数学证明、译校或者PDF编译验收。
