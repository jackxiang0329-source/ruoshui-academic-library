# 原书图表核验台账（Raffoul 2025）
 
> 按用户上传PDF物理页记号；“已译图注”不等于“图形完成”。

| 原PDF物理页 | 编号及内容 | 译稿位置 | 状态 |
|---|---|---|---|
| 10—16 | 前言章节关系图 | `frontmatter.tex` | TikZ结构图已绘，原图视觉未验收 |
| 17—22 | 第1章开篇 | `chapter-01.tex` | 该范围无独立插图 |
| 42—45 | 表1.1：基本数列的前向差分 | `chapter-01-part-13.tex` | 已以TeX转录；视觉未验收 |
| 48—50 | 表1.2：基本数列的反差分 | `chapter-01-part-14.tex` | 原印数学勘误已标记；排版未验收 |
| 60—61 | 图2.1：递推增长与衰减 | `chapter-02.tex` | TikZ仅示意；曲线一致性待核 |
| 75 | 图2.2：Logistic增长至平衡 | `chapter-02-part-21-logistic.tex` | TikZ仅示意，非严格数值轨道 |
| 76 | 图2.3：初值1000的四周期轨道 | `figures/raffoul-figure-2-3.tex`及`chapter-02-part-21-logistic-cont.tex` | 已按$N_{n+1}=(3.52-0.00042N_n)N_n$计算0—52次迭代并绘制TikZ，原图及PDF视觉待复核 |
| 79 | 图2.4：倍周期分岔图 | `chapter-02-part-21-logistic-cont.tex` | 图注、参数已译，数值图待复绘 |
| 80 | 图2.5：线性增长率 | `figures/raffoul-figure-2-5.tex` | 已对照原图直线与坐标轴结构用TikZ重绘，待实际PDF视觉复核 |
| 81 | 图2.6：非线性增长率 | `figures/raffoul-figure-2-6.tex` | 已对照原图正向递减渐近曲线用TikZ重绘，待实际PDF视觉复核 |

下一轮图形首要任务：以真实迭代重绘图2.4的倍周期分岔图；逐项核对现有图2.3的实际坐标刻度、参数与原图，以及图2.5、2.6的版面尺寸。未完成实际XeLaTeX和视觉核对前不得将Q3标为“通过”。
