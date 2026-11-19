# 翻译进度

- 底本为用户提供的第三版（Springer，2005），共 546 页，SHA-256 为 `c90911c5b095c1da1b8e0659d884714ec9360fac78a5eaa1dbc5e62f442e800a`。
- 唯一编译入口为 [main.tex](main.tex)。初始工作基于 `main` 的 `d11990567ff3a73822010b0d76b0d2bf570b14fd`。
- 第二批续译基线为 2026-11-19 的 `main` 提交 `d4964f230a56aa556448dfd54766f9f9af1eb7ef`。
- 第三批续译基线为 2026-11-19 的 `main` 提交 `bb5fc97812368764baa2646692c6faaad7e733f6`。

| 原书印页 | 上传 PDF 页序 | 内容 | 译稿 |
|---|---|---|---|
| v–vii | 4–6 | 第三版前言及章节依赖图 | [前言](preface.tex)、[TikZ 图](figures/preface-chapter-dependencies.tex) |
| ix–xiii | 7–11 | 第二版、第一版前言 | [前言](preface.tex) |
| xxi–xxii | 17–18 | 符号表 | [符号表](symbols.tex) |
| 1–9（至 §1.3 之前） | 19–27 | §1.1–§1.2，式 (1.1.1)–(1.1.2)、(1.2.1)–(1.2.12)，例 1.1–1.4、表 1.1–1.2、习题 1–15 | [第 1 章](chapters/01-introduction.tex) |
| 9–20（至 §1.4 之前） | 27–38 | §1.3，图 1.1–1.11、公式 (1.3.1)–(1.3.9)、习题 1–15 及题内图 | [第 1 章](chapters/01-introduction.tex)、[TikZ](figures/01-equilibria.tex) |
| 20–35（至 §1.6 之前） | 38–53 | §1.4–§1.5，表 1.3、图 1.12–1.24、式 (1.4.1)–(1.4.3) 和 (1.5.1)–(1.5.5)、两组习题共 27 题 | [第 1 章](chapters/01-introduction.tex)、[TikZ](figures/01-numerical-stability.tex) |

正文从原书印页 35（上传 PDF 第 53 页）§1.6「周期点与周期轨道」续译。原书整本目录、系列页、出版信息页及其余正文和书末材料仍待译入。译稿目录由 LaTeX 按已译内容生成。
