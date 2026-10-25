# 《一学期概率论教程》中文 LaTeX 研读译稿

- 原书：*A One-Semester Course on Probability* — Jolanta Misiewicz（Springer Undergraduate Mathematics Series，2025）
- DOI：<https://doi.org/10.1007/978-3-031-86681-4>
- 原始依据：用户上传的英文 PDF，共 **210 个物理页**；原著正文第 1 页对应 PDF 第 13 页。
- GitHub 私有仓库：`jackxiang0329-source/math_tran` 的 `books/misiewicz-probability-zh/`。
- 结构：官方 **ElegantBook 4.7** 类文件（继承仓库的 `templates/elegantbook/`）、中文 A4、XeLaTeX、TikZ 矢量封面。
- 翻译原则：忠实于源文、保留原节次/定理/证明/习题/公式，数学符号一致；不擅自增删原著内容。重大误印以明确译校注或质量报告揭示。
- 版权：仅供私有研读，不包含原 PDF，不代表已取得公开翻译、出版、传播或商业许可。

## 六轮翻译路线

| 批次 | 预定范围 | 状态 |
|---|---|---|
| 1/6 | 卷首、前言、第 1 章、第 2 章 2.1—2.3 节及对应习题 | **已提交首译源码；远端编译未验** |
| 2/6 | 第 2 章 2.4—2.10 节、习题 51—144；第 3 章 3.1 节与习题 145—153 | **已提交首译源码；远端编译待验** |
| 3/6 | 第 3 章余部；第 4 章（期望值） | 未开始 |
| 4/6 | 第 5 章（随机变量参数）；第 6 章（特征函数） | 未开始 |
| 5/6 | 第 7 章（极限定理）；第 8 章（测度扩张与条件期望） | 未开始 |
| 6/6 | 第 9 章习题提示与答案、附录、参考文献、索引；跨章术语一致性审核 | 未开始 |

> 实际断点以每批 `progress.md` 页码台账为准。第 3 批从 **原书第 3.2 节、PDF 第 61 页** 开始；已录入的 3.1 节及习题 145—153 不重复。

## 文件

- `main.tex`：单一可编译入口及原著书目信息
- `elegantbook.cls`：直接复用本仓库 ElegantBook 4.7 模板版本
- `cover-design.tex`：完全由 TikZ 构成的矢量封面
- `chapters/preface.tex`：前言与致谢、声明
- `chapters/ch01.tex`、`chapters/ch01-exercises.tex`：第 1 章及 26 道习题
- `chapters/ch02-{1,2,3}.tex`：第 2 章 2.1—2.3 节、性质及习题 27—50（按原书印刷题号）
- `chapters/ch02-{4,5,6,7,8,9,10}*.tex`：第 2 章后半部、定理证明、全部习题 51—144
- `chapters/ch03-1*.tex`：第 3 章 3.1 节随机变量定义及习题 145—153
- `glossary.md`：重要专业术语译名
- `progress.md`：源页追踪、批次进展
- `quality-check.md`：原书差错疑点、未完成校验、下一步清单
- `.github/workflows/build-misiewicz-probability-zh.yml`：GitHub Actions 上的远端 XeLaTeX 构建

## GitHub 远端构建

在 GitHub Actions 中运行 `Misiewicz probability Chinese ElegantBook` 工作流，使用两遍 XeLaTeX 生成 PDF 预览构建物；本地无需生成交付文件。也可在已安装 TeX Live 的环境下进入此目录执行 `xelatex main.tex` 两次。**2026-10-25 首次远端运行状态为失败，作业未返回执行步骤、未获编译日志；并无已验证的 PDF 产物。**请以 Actions 实际作业日志为准，细节见 `quality-check.md`。

## 学术质量约束

数学定义、概率测度公理、有限/可列可加性、容斥、连续性以及已录入的 153 条习题题干必须逐式核对；原书的错误、不清晰题意和重复编号登记到 `quality-check.md`，译稿以显著说明标识。不补造作者未给出的习题答案。
