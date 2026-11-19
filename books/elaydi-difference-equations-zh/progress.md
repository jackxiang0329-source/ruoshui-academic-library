# 翻译进度

- 底本为用户提供的第三版（Springer，2005），共 546 页，SHA-256 为 `c90911c5b095c1da1b8e0659d884714ec9360fac78a5eaa1dbc5e62f442e800a`。
- 唯一编译入口为 [main.tex](main.tex)。初始工作基于 `main` 的 `d11990567ff3a73822010b0d76b0d2bf570b14fd`。
- 第二批续译基线为 2026-11-19 的 `main` 提交 `d4964f230a56aa556448dfd54766f9f9af1eb7ef`。
- 第三批续译基线为 2026-11-19 的 `main` 提交 `bb5fc97812368764baa2646692c6faaad7e733f6`。
- 第四批续译基线为 2026-11-19 的 `main` 提交 `55d28f63cdf04129681cc4176fb318f5adf3eb72`。
- 第五批续译基线为 2026-11-19 的 `main` 提交 `21977069d935739ca44726a7c9c4922edfa1ce1f`。
- 第六批续译基线为 2026-11-19 的 `main` 提交 `f732778ab7553ed8a38902a6ddd44024a7503b18`。

| 原书印页 | 上传 PDF 页序 | 内容 | 译稿 |
|---|---|---|---|
| v–vii | 4–6 | 第三版前言及章节依赖图 | [前言](preface.tex)、[TikZ 图](figures/preface-chapter-dependencies.tex) |
| ix–xiii | 7–11 | 第二版、第一版前言 | [前言](preface.tex) |
| xxi–xxii | 17–18 | 符号表 | [符号表](symbols.tex) |
| 1–9（至 §1.3 之前） | 19–27 | §1.1–§1.2，式 (1.1.1)–(1.1.2)、(1.2.1)–(1.2.12)，例 1.1–1.4、表 1.1–1.2、习题 1–15 | [第 1 章](chapters/01-introduction.tex) |
| 9–20（至 §1.4 之前） | 27–38 | §1.3，图 1.1–1.11、公式 (1.3.1)–(1.3.9)、习题 1–15 及题内图 | [第 1 章](chapters/01-introduction.tex)、[TikZ](figures/01-equilibria.tex) |
| 20–35（至 §1.6 之前） | 38–53 | §1.4–§1.5，表 1.3、图 1.12–1.24、式 (1.4.1)–(1.4.3) 和 (1.5.1)–(1.5.5)、两组习题共 27 题 | [第 1 章](chapters/01-introduction.tex)、[TikZ](figures/01-numerical-stability.tex) |
| 35–43（至 §1.7 之前） | 53–61 | §1.6，定义 1.18、1.20，例 1.19、1.22、1.24，定理 1.21、引理 1.23、式 (1.6.1)–(1.6.5)、图 1.25–1.30、20 道习题 | [第 1 章续](chapters/01-periodic-and-logistic.tex)、[插图](figures/01-periodic-cycles.tex) |
| 43–50（至 §1.8 之前） | 61–68 | §1.7，式 (1.7.1)–(1.7.10)、定理 1.25、表 1.4、图 1.31–1.35、19 道习题 | [第 1 章续](chapters/01-periodic-and-logistic.tex)、[插图](figures/01-periodic-cycles.tex) |
| 50–55 | 68–73 | §1.8，定义 1.26、1.29，例 1.27、1.28、1.32，定理 1.30、引理 1.31、图 1.36–1.37、10 道习题 | [第 1 章续](chapters/01-periodic-and-logistic.tex)、[插图](figures/01-periodic-cycles.tex) |
| 57–64（至 §2.2 之前） | 75–82 | 第 2 章导言、§2.1 差分学、式 (2.1.1)–(2.1.22)、表 2.1、17 道习题 | [第 2 章](chapters/02-linear.tex) |
| 64–75（至 §2.3 之前） | 82–93 | §2.2 线性差分方程的一般理论、式 (2.2.1)–(2.2.18)、16 道习题 | [第 2 章](chapters/02-linear.tex) |
| 75–82 | 93–100 | §2.3 常系数线性齐次方程、式 (2.3.1)–(2.3.15)、图 2.1、表 2.2、22 道习题 | [第 2 章续](chapters/02-constant-coefficients.tex)、[TikZ 图](figures/02-fibonacci-rabbits.tex) |
| 83–90 | 101–108 | §2.4 待定系数与常数变易法、式 (2.4.1)–(2.4.27)、图 2.2、表 2.3、20 道习题 | [第 2 章续](chapters/02-nonhomogeneous.tex) |
| 91–98（至 §2.6 之前） | 109–116 | §2.5 解的极限行为、式 (2.5.1)–(2.5.10)、图 2.3–2.4、15 道习题 | [第 2 章续](chapters/02-limiting-behavior.tex)、[TikZ 图](figures/02-limiting-behavior.tex) |
| 98–104（至 §2.7 之前） | 116–122 | §2.6 非线性方程的线性化、式 (2.6.1)–(2.6.15)、图 2.5、16 道习题 | [第 2 章续](chapters/02-nonlinear-transformations.tex) |
| 104–116 | 122–134 | §2.7 四类应用、式 (2.7.1)–(2.7.28)、图 2.6–2.10、18 道习题 | [第 2 章续](chapters/02-applications.tex)、[TikZ 图](figures/02-applications.tex) |

第 1、2 章已译完。第六批新增 69 道习题。正文从原书印页 117（上传 PDF 第 135 页）第 3 章「线性差分方程组」续译。原书整本目录、系列页、出版信息页及其余正文和书末材料仍待译入。译稿目录由 LaTeX 按已译内容生成。
