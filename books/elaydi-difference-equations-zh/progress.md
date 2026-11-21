# 翻译进度

- 底本为用户提供的第三版（Springer，2005），共 546 页，SHA-256 为 `c90911c5b095c1da1b8e0659d884714ec9360fac78a5eaa1dbc5e62f442e800a`。
- 唯一编译入口为 [main.tex](main.tex)。初始工作基于 `main` 的 `d11990567ff3a73822010b0d76b0d2bf570b14fd`。
- 第 2–26 批次原始提交 SHA 与日期已归入 [精简前进度台账](https://github.com/jackxiang0329-source/ruoshui_math_tran/blob/bcba2f47d6ed8b20ab309b7d91cbad7879bafb54/books/elaydi-difference-equations-zh/progress.md)，可从 Git 历史完整追溯；以下逐页、逐章节译稿对照表保留原文。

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
| 57–64（至 §2.2 之前） | 74–81 | 第 2 章导言、§2.1 差分学、式 (2.1.1)–(2.1.22)、表 2.1、17 道习题 | [第 2 章](chapters/02-linear.tex) |
| 64–75（至 §2.3 之前） | 81–92 | §2.2 线性差分方程的一般理论、式 (2.2.1)–(2.2.18)、16 道习题 | [第 2 章](chapters/02-linear.tex) |
| 75–82 | 92–99 | §2.3 常系数线性齐次方程、式 (2.3.1)–(2.3.15)、图 2.1、表 2.2、22 道习题 | [第 2 章续](chapters/02-constant-coefficients.tex)、[TikZ 图](figures/02-fibonacci-rabbits.tex) |
| 83–90 | 100–107 | §2.4 待定系数与常数变易法、式 (2.4.1)–(2.4.27)、图 2.2、表 2.3、20 道习题 | [第 2 章续](chapters/02-nonhomogeneous.tex) |
| 91–98（至 §2.6 之前） | 108–115 | §2.5 解的极限行为、式 (2.5.1)–(2.5.10)、图 2.3–2.4、15 道习题 | [第 2 章续](chapters/02-limiting-behavior.tex)、[TikZ 图](figures/02-limiting-behavior.tex) |
| 98–104（至 §2.7 之前） | 115–121 | §2.6 非线性方程的线性化、式 (2.6.1)–(2.6.15)、图 2.5、16 道习题 | [第 2 章续](chapters/02-nonlinear-transformations.tex) |
| 104–116 | 121–133 | §2.7 四类应用、式 (2.7.1)–(2.7.28)、图 2.6–2.10、18 道习题 | [第 2 章续](chapters/02-applications.tex)、[TikZ 图](figures/02-applications.tex) |
| 117–125（至 §3.2 之前） | 134–142 | 第 3 章导言、§3.1 自治系统与 Putzer 算法，式 (3.1.1)–(3.1.18)、定理 3.1、例 3.2–3.3、图 3.1 及 15 道习题 | [第 3 章](chapters/03-autonomous.tex) |
| 125–135（至 §3.3 之前） | 142–152 | §3.2 基本矩阵、状态转移矩阵、Abel 公式、常数变易法与伴随矩阵，式 (3.2.1)–(3.2.20)、定理等编号 3.4–3.18、例 3.19 及 19 道习题 | [第 3 章续](chapters/03-basic-theory.tex) |
| 135–153（至 §3.4 之前） | 152–170 | §3.3 可对角化矩阵、Jordan 标准形、分块对角矩阵，式 (3.3.1)–(3.3.16)、编号 3.20–3.27 及 23 道习题 | [第 3 章 §3.3](chapters/03-jordan.tex) |
| 153–159（至 §3.5 之前） | 170–176 | §3.4 线性周期系统、Floquet 分解与乘子，式 (3.4.1)–(3.4.12)、编号 3.28–3.35 及 9 道习题 | [第 3 章 §3.4](chapters/03-periodic.tex) |
| 159–172 | 176–189 | §3.5 Markov 链、两国贸易模型和热方程，定理 3.36、例 3.37–3.40、式 (3.5.1)–(3.5.23)、图 3.2–3.5 及 14 道习题 | [第 3 章 §3.5](chapters/03-applications.tex) |
| 173–176（至 §4.2 之前） | 190–193 | 第 4 章导言及 §4.1 矩阵范数，定义 4.1、式 (4.1.1)–(4.1.3)、图 4.1、表 4.1 及 7 道习题 | [第 4 章 §4.1](chapters/04-norms.tex) |
| 176–184（至 §4.3 之前） | 193–201 | §4.2 稳定性与吸引性，式 (4.2.1)–(4.2.9)、编号 4.2–4.8、图 4.2–4.7 及 11 道习题 | [第 4 章 §4.2](chapters/04-stability-notions.tex)、[概念图](figures/04-stability-notions.tex)、[例题图](figures/04-stability-examples.tex) |
| 184–194（至 §4.4 之前） | 201–211 | §4.3 线性系统稳定性、稳定子空间、周期系统与迭代法，式 (4.3.1)–(4.3.19)、编号 4.9–4.17 及 15 道习题 | [第 4 章 §4.3](chapters/04-linear-stability.tex) |
| 194–204（至 §4.5 之前） | 211–221 | §4.4 相空间分析、式 (4.4.1)–(4.4.4)、例 4.18–4.19、图 4.8–4.21 及 7 道习题 | [第 4 章 §4.4](chapters/04-phase-space.tex) |
| 204–218 | 221–235 | §4.5 Lyapunov 直接法、LaSalle 不变性原理、Lyapunov 矩阵方程、式 (4.5.1)–(4.5.14)、编号 4.20–4.31、图 4.22–4.26 及 17 道习题 | [第 4 章 §4.5](chapters/04-lyapunov.tex) |
| 219–229（至 §4.7 之前） | 236–246 | §4.6 非线性系统的线性近似、离散 Gronwall 不等式、编号 4.32–4.39、式 (4.6.1)–(4.6.20)、13 道习题 | [第 4 章 §4.6](chapters/04-linearization.tex) |
| 229–238（至 §4.7.5 之前） | 246–255 | §§4.7.1–4.7.4，两年龄组、寄主与拟寄生物、经济周期、Nicholson–Bailey 模型，式 (4.7.1)–(4.7.29)、图 4.27–4.31 | [第 4 章 §4.7](chapters/04-applications.tex) |
| 238–243 | 255–260 | §4.7.5 拟谷盗 LPA 模型，式 (4.7.30)–(4.7.42)、定理 4.40、图 4.32–4.33、两个开放问题 | [第 4 章 §4.7.5](chapters/04-flour-beetles.tex) |
| 245–251（至 §5.2 之前） | 261–267 | 第 5 章导言及 §5.1 线性标量方程、Schur–Cohn 判据、时滞判据、式 (5.1.1)–(5.1.37)、图 5.1 | [第 5 章 §5.1](chapters/05-higher-order.tex) |
| 251–256（至 §5.3 之前） | 267–272 | §5.2 稳定性的充分条件、Gershgorin 圆盘、式 (5.2.1)–(5.2.8)、图 5.2、§§5.1–5.2 的 12 道习题 | [第 5 章 §5.2](chapters/05-sufficient-conditions.tex) |
| 256–261（至 §5.4 之前） | 272–277 | §5.3 线性化、式 (5.3.1)–(5.3.14)、10 道习题 | [第 5 章 §5.3](chapters/05-linearization.tex) |
| 261–268（至 §5.5 之前） | 277–284 | §5.4 非线性方程的全局稳定性，编号 5.17–5.23、式 (5.4.1)–(5.4.6) 及 19 道习题（含开放问题） | [全局稳定性](chapters/05-global-stability.tex) |
| 268–272 | 284–288 | §5.5 拟谷盗 LPA 与蚊虫种群模型，编号 5.24–5.27、式 (5.5.1)–(5.5.13) | [应用](chapters/05-applications.tex) |
| 273–282（至 §6.2 之前） | 289–298 | 第 6 章导言与 §6.1，收敛域、移位、初值与终值、卷积、例 6.1–6.5、式 (6.1.1)–(6.1.15)、图 6.1–6.3 及 22 道习题 | [Z 变换定义与例题](chapters/06-z-transform.tex) |
| 282–291（至 §6.3 之前） | 298–307 | §6.2 逆 Z 变换、幂级数与部分分式、反演积分，例 6.6–6.11、式 (6.2.1)–(6.2.12)、图 6.4–6.5 及 11 道习题 | [逆 Z 变换](chapters/06-inverse-z-transform.tex) |
| 291–295（至 §6.4 之前） | 307–311 | §6.3 标量卷积型 Volterra 方程，定义、定理及引理 6.12–6.17、式 (6.3.1)–(6.3.12) 及 12 道习题 | [标量 Volterra 方程](chapters/06-volterra-scalar.tex) |
| 295–299（至 §6.5 之前） | 311–315 | §6.4 显式稳定性判据，定理 6.18–6.20、式 (6.4.1)–(6.4.8)、图 6.6 及 12 道习题 | [显式判据](chapters/06-volterra-criteria.tex) |
| 299–305（至 §6.6 之前） | 315–321 | §6.5 矩阵 Volterra 系统、谱判据与 Lyapunov 泛函，式 (6.5.1)–(6.5.14)、编号 6.21–6.26 及 10 道习题 | [Volterra 系统](chapters/06-volterra-systems.tex) |
| 305–308（至 §6.7 之前） | 321–324 | §6.6 基本矩阵与常数变易，定理 6.27、式 (6.6.1)–(6.6.7) 及 13 道习题 | [常数变易公式](chapters/06-variation-of-constants.tex) |
| 308–311 | 324–327 | §6.7 Z 变换与 Laplace 变换、双线性变换图 6.7、表 6.1 的 27 项变换对 | [变换比较](chapters/06-laplace-comparison.tex)、[变换表](chapters/06-transform-table.tex) |
| 313–319 | 328–334 | 第 7 章引言与 §7.1 三项差分方程、振动阈值、编号 7.1–7.7、式 (7.1.1)–(7.1.16) 及 12 道习题 | [三项差分方程](chapters/07-oscillation-three-term.tex) |
| 320–327（至 §7.3 之前） | 335–342 | §7.2 自伴二阶方程、广义零点、Sturm 分离定理与 Riccati 变换，编号 7.8–7.17、式 (7.2.1)–(7.2.15) 及 16 道习题 | [自伴二阶方程](chapters/07-self-adjoint.tex) |
| 327–333 | 342–348 | §7.3 非线性振动判据、多时滞与 Pielou 方程，编号 7.18–7.21、式 (7.3.1)–(7.3.17) 及 8 道习题 | [非线性差分方程](chapters/07-nonlinear-oscillation.tex) |
| 335–340（至 §8.2 之前） | 349–354 | 第 8 章引言与 §8.1 大 O、小 o、渐近等价、编号 8.1–8.6 及 16 道习题 | [近似工具](chapters/08-asymptotic-tools.tex) |
| 340–351（至 §8.3 之前） | 354–365 | §8.2 庞加莱–佩龙定理、无穷乘积、Wimp 渐近表示、式 (8.2.1)–(8.2.28) 及 20 道习题 | [庞加莱定理](chapters/08-poincare.tex) |
| 351–360（至 §8.4 之前） | 365–374 | §8.3 普通二分性、常数变易公式、离散 Levinson 定理、式 (8.3.1)–(8.3.17) 及 14 道习题 | [渐近对角系统](chapters/08-asymptotically-diagonal.tex) |
| 360–369（至 §8.5 之前） | 374–383 | §8.4 高阶差分方程、Evgrafov 与 Coffman 定理、式 (8.4.1)–(8.4.32) 及 17 道习题 | [高阶差分方程](chapters/08-high-order.tex) |
| 369–376 | 383–390 | §8.5 二阶差分方程、极小解和 Newton–Puiseux 图、式 (8.5.1)–(8.5.20)、图 8.1–8.2 及 10 道习题 | [二阶差分方程](chapters/08-second-order.tex) |
| 377–382（至 §8.7 之前） | 391–396 | §8.6 Birkhoff–Adams 定理、Apéry 序列和 Laguerre 多项式、式 (8.6.1)–(8.6.17) 及 6 道习题 | [Birkhoff 定理](chapters/08-birkhoff.tex) |
| 382–387（至 §8.8 之前） | 396–401 | §8.7 非线性扰动、常数变易、式 (8.7.1)–(8.7.13) 及 14 道习题 | [非线性差分方程](chapters/08-nonlinear-asymptotic.tex) |
| 387–395 | 401–409 | §8.8 Coffman 与 Pituk 的结果、庞加莱定理的系统版本、式 (8.8.1)–(8.8.10) 及 3 道专题研究 | [庞加莱与佩龙定理的推广](chapters/08-poincare-extensions.tex) |
| 397–400（至 §9.2 之前） | 410–413 | 第 9 章 §9.1 连分数、Möbius 变换与逼近分数的求和公式，式 (9.1.1)–(9.1.10) | [连分数的基本递推公式](chapters/09-continued-fractions.tex) |
| 400–408（至 §9.3 之前） | 413–421 | §9.2 连分数的等价变换、Pincherle 判据，式 (9.2.1)–(9.2.14) 及 16 道习题 | [连分数的收敛性](chapters/09-convergence.tex) |
| 408–413（至 §9.4 之前） | 421–426 | §9.3 无穷级数、正规连分数、丢番图方程，式 (9.3.1)–(9.3.9) 及 11 道习题 | [连分数与无穷级数](chapters/09-series.tex) |
| 413–417（至 §9.5 之前） | 426–430 | §9.4 Jacobi、Legendre、Gegenbauer、Laguerre 与 Hermite 多项式，式 (9.4.1)–(9.4.15) | [经典正交多项式](chapters/09-orthogonal-polynomials.tex) |
| 417–421（至 §9.6 之前） | 430–434 | §9.5 正交多项式的三项递推，式 (9.5.1)–(9.5.19)、§§9.4–9.5 的 15 道习题 | [正交多项式的基本递推公式](chapters/09-orthogonal-recurrence.tex) |
| 421–428 | 434–441 | §9.6 极小解、伴随多项式与积分表示，Gegenbauer 和 Chebyshev 实例，式 (9.6.1)–(9.6.17) 及 12 道习题 | [极小解、连分数与正交多项式](chapters/09-minimal-orthogonal.tex) |
| 429–432（至 §10.2 之前） | 442–445 | §10.1 离散控制、采样、零阶保持、直流电动机，式 (10.1.1)–(10.1.9) 与图 10.1–10.4 | [控制理论引言](chapters/10-control-introduction.tex) |
| 432–445 | 445–458 | §10.2 能控矩阵、两种能控标准形，式 (10.2.1)–(10.2.17)、图 10.5 与 21 道习题 | [能控性](chapters/10-controllability.tex) |
| 446–456 | 459–469 | §10.3 能观矩阵、对偶性、可构造性与能观标准形，式 (10.3.1)–(10.3.12)、图 10.6–10.10 和 16 道习题 | [能观性](chapters/10-observability.tex) |
| 457–467（至 §10.5 之前） | 470–480 | §10.4 极点配置、反馈镇定与增益构造，式 (10.4.1)–(10.4.13)、图 10.11–10.12 与 16 道习题 | [状态反馈镇定](chapters/10-state-feedback.tex) |
| 467–475 | 480–488 | §10.5 全阶与降阶观测器、特征值分离定理，式 (10.5.1)–(10.5.13)、图 10.13–10.14 与 8 道习题 | [观测器](chapters/10-observers.tex) |
| 477–480 | 489–492 | 非双曲不动点、Taylor 判据、二次迭代及 May 模型 | [附录 A](chapters/appendix-a-nonhyperbolic.tex) |
| 481–482 | 493–494 | 广义 Vandermonde 矩阵与重根合并行列式 | [附录 B](chapters/appendix-b-vandermonde.tex) |
| 483–485 | 495–497 | 区间迭代的收敛、二周期判据及不可微映射的稳定性 | [附录 C](chapters/appendix-c-continuous-maps.tex) |
| 487–490 | 498–501 | 稳定与不稳定流形、拓扑共轭、图 D.1–D.3 | [附录 D](chapters/appendix-d-invariant-manifolds.tex) |
| 491–497 | 502–508 | Levin–May 定理、单位圆穿越及图 E.1 | [附录 E](chapters/appendix-e-levin-may.tex) |
| 499 | 509 | 八类经典正交多项式及其递推系数表 | [附录 F](chapters/appendix-f-orthogonal-polynomials.tex) |
| 501 | 510 | 二项式恒等式、Leibniz 公式及 Jacobi 权函数乘积的高阶导数 | [附录 G](chapters/appendix-g-identities.tex) |
| 503–507（至第 3.1 节习题答案之前） | 511–515 | 第 1–2 章选答与提示 | [译稿](chapters/answers-chapters-01-02.tex) |
| 507–511（自第 3.1 节习题答案起） | 515–519 | 第 3–5 章选答与提示 | [译稿](chapters/answers-chapters-03-05.tex) |
| 512–516 | 520–524 | 第 6–10 章选答与提示 | [译稿](chapters/answers-chapters-06-10.tex) |

第 1–10 章正文、章内习题、附录 A–G，以及「部分习题的答案与提示」全部 46 组、194 条均已译完。下一起点为原书印页 517（上传 PDF 第 525 页）「Maple 程序」。原书整本目录、系列页、出版信息页及其他书末材料仍待译入。译稿目录由 LaTeX 按已译内容生成。

已按实测页序订正第 2 章起各条记录：上传版原书印页 57 对应 PDF 第 74 页，印页 159 对应 PDF 第 176 页。

| 517–522 | 525–530 | Maple 程序：\texttt{rsolve}、蛛网图、分岔图、四初始点相图，含原印笔误译校注；源文件已接入 ElegantBook 正稿 | [Maple 程序](chapters/maple-programs.tex) |

第二十七批新增 Maple 程序部分（原印 pp.517–522）。尚余原印 pp.523–529 参考文献与 pp.530–538 主题索引。程序已作数学回代与代码静态检查；当前环境无 Maple 执行器，功能与绘图需要单独验收。本批本地增量校阅PDF使用 ctexbook 临时入口；ElegantBook 全书累积版和远端 Actions 尚未验收。

第二十七批第二阶段：按原印 pp.523–529 整理全部 148 条英文原著参考文献，编号连续、独立增量PDF为 A4 15 页。文献题录保留原语种，未逐条校订原印拼写。对应源码 [参考文献](chapters/references-original.tex)；[增量 PDF（ctexbook 预览，不是整书 ElegantBook 版）](https://github.com/jackxiang0329-source/ruoshui_math_tran/blob/d75050e0b5fab3e861ad55b9c4e5962559f7bea6/books/elaydi-difference-equations-zh/builds/batch27-incremental-ctexbook.pdf)，SHA-256 `bdd0cb9801b1d1064244cf48868dd5c75dae5d58c3b9d91bf324dc2adf9a3673`。原书尚余印页 pp.530–538 主题索引。


### 2026-11-21，第二十八批：原著主题索引首轮中英对照

- 基线：`main` 的 `00212610ba0f1094f8e87e2231dd3fe9dcc10475`；底本为用户提供的 Elaydi 第三版，索引印页 531–539（上传 PDF 第 538–546 页）。
- 已按原索引英文顺序录入 **702 条词目及其原书印页页码**，其中 **645 条**做首轮中文术语标注，全部已译词目保留英文原词用于逐条校核。未完成中文术语复核的条目仍保留英文，不冒称索引已全译。
- 权威源码：`chapters/index-zh-english.tex`，已接入 ElegantBook 4.7 的 `main.tex`；页码属于原英文书，不等于中文译稿页码。
- 下一断点：补完索引中余下 57 条中文术语，逐条对照原图特别是上下标、转录断行；对全书 XeLaTeX 重新编译并视觉验收。当前 GitHub Actions 既往任务未通过，本批不宣称累积 PDF 已成功生成。


### 2026-11-21，第29批：完善索引译名及原著出版信息

- 依据原著索引印页 531–539 延续第28批录入，在 702 个词目中另补 39 个中文标注；当前共有 684 个已标注中文，仍有 18 个保留外文的人名/专有名词，不随意编造罕见姓名的中文音译。原文及原著印页页码保留。
- 核对原书版权页 PDF 第 1–3 页，译入第三版、2005年、ISBN 0-387-23059-9、Undergraduate Texts in Mathematics 丛书及其编辑信息；新增 `frontmatter/bibliographic-note.tex` 并接入 ElegantBook 主入口。
- PDF 仍须通过 Actions 或独立 XeLaTeX 完整复编才算更新交付。

- 第二十九批复核：庞加莱—佩龙同名索引另一处原语种项补入中文标注；目前合计 **685/702** 项。其余 **17** 项均是暂留英文的人名/专名。具体译名需要与原版参考文献逐一核查。


### 第30批：原著英汉章节目录对照与跨页符号表

- 底本 Elaydi 第三版上传 PDF 第 12–16 页：译录 **61 个一级节标题**，逐条保留英文原标题、节号与原著印页（仅选一级节，非三级小节）。新增 `frontmatter/original-contents-concordance.tex` 并接入 ElegantBook。
- 原书印页 xxi–xxii 的 39 项符号列表布局改由 `longtable` 跨页排版，以降低正文前置页原单页 `tabular` 越界风险；不改变原数学符号含义。
- 本次只新增目录的结构性翻译和排版修订；已译正文章节保持不变。GitHub Actions 若仍未启动具体步骤，无法据此判断 PDF 编译通过。


### 第30批完整 PDF 可复现编译后备方案

- 新增 `scripts/build_difference_books.py`：利用仓库既有 ElegantBook 4.7 类文件和 XeLaTeX 复编两书，核验 PDF 完整性、最小页数、A4 页面尺寸及 SHA-256，必要时经明确 `--push` 将两本 PDF 及校验和提交并推送 GitHub。
- 源码构建工具已推送，但当前连接未实际产生完整 PDF；此前 Actions 作业执行步骤为空且状态失败，故不得把后备编译脚本的存在写作 PDF 已发布。


### 2026-11-21，第31批参考书目中文题名全量补译

- Elaydi 原著 148 条文献：原著引文序号、作者、英文篇名/书名、期刊出版信息按原稿保留，每条紧跟一行**中文检索译名**。该译名不是已出版中文译本的官方题名，也不替换引用元数据。
- 两书均增加基于仓库内 ElegantBook 4.7 官方类文件的 历史书目校阅入口（已从最新工作树精简，Git 历史可恢复），方便单独编译新增书目；**全书**仍从 `main.tex` 生成。
- 第31批双语书目源码结构、每条英汉配对与独立校阅版入口写入 `scripts/verify_difference_books.py` 自动检查。当前 GitHub Actions 尚未提供编译通过证据，不能标记新 PDF 为已发布。

- 第31批附加索引术语核校：将 `positive innerwise` 统一为“内核行列式全正”，并调整 Casoratian `W(n)`、Weierstrass `M` 的数学排版。英文原词、页码及 702 条索引总数不变。


### 第32批：原著主题索引 702 条全部补齐首轮中文标注

- Elaydi 原著索引印页 531–539 的 **702 个英文词目**现均附有中文译名或数学符号解释，原英文词目及原著页码完整保留。
- 本轮补译最后 **17 个专有姓名**（Costantino、Dannan、Dennis、Desharnais、Eynden、Gyori、Haddock、Hautus、Henrici、Henson、Hooker、Kreuser、Kuang、Kulenovic、Kuruklis、Meschkowski、Pituk 等，含合著者），出于学术谨慎明确标注“暂译”；这些中文音译不是已有标准译名的认证。
- 校对脚本应检查索引 702 条及完整标注，后续仍需逐页确认与原著索引的印刷细节和全书 PDF 实际编译。

- 第32批严校：新增 9 组跨两书公式的精确/数值回归测试，已在独立 Python 标准库环境通过；GitHub `scripts/test_difference_math_batch32.py` 中有复现入口。

- 第32批外部书目交叉验收：Elaydi 文献 [15]、[21]、[40] 的书名/论文名分别与 Springer、PubMed、DOI 出版记录对照并订正；原著自身印误已在 `quality-check.md` 中保留更正证据，条目总数仍为148。


### 第34批：工作树精简与历史可追溯性（2026-11-21）

- 正式编译统一走 `main.tex`（ElegantBook 4.7），删除工作树的第27批 `ctexbook` 增量 PDF／入口，以及第31批独立书目预览入口；历史文件仍在 Git 提交 `d75050e0b5fab3e861ad55b9c4e5962559f7bea6` 中，不删除任何正式正文、参考文献、插图或检查记录。
- 原 `builds/` 历史预览目录从当前 Git 树移除；未来实际通过验收的 `full-elegantbook.pdf` 及 SHA-256 由脚本和工作流自动重建该目录。
- `README.md` 改为项目入口、核心成果与构建说明；历史发布列表统一链接到仓库 Releases。保留章节分文件结构，避免后续译校丢失可追溯性。


### 第35批：版本台账与构建说明二次精简（2026-11-21）

- 删除此文件开头重复列出的第 2–26 批逐个 Git SHA 条目，改为链接历史提交；**所有原书页码／译文对应关系、数学问题、章节断点与后续里程碑仍保持原文**。
- 完整 ElegantBook PDF 编译与交付状态统一维护在 [构建状态](../../docs/difference-equations-compile-status.md)，不再重复维护过期 Runner 状态和临时预览文件清单。
- 本轮再次核查章节内部的 `\\input`：§6 的 `chapters/06-transform-table.tex` 已从 `chapters/06-laplace-comparison.tex` 引入。**这些并非游离文件，不能删除。**
