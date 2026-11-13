# 概率论与数理统计 · TikZ 百图

三千弱水 · ElegantBook 4.7。按大学概率论与数理统计的常见教学顺序编排，计划绘制 100 幅原创、可编辑的 TikZ 图。每图有独立源码、连续三位图号和图注。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001—017 | 样本空间、事件运算、条件概率、贝叶斯公式、独立性与离散分布入门 | 17 幅完成 |
| 2 | 018—034 | 泊松分布、分布函数、连续型随机变量、常见连续分布及变量变换 | 17 幅完成，累计 34 幅 |
| 3 | 035—051 | 多维随机变量、联合与边缘分布、条件分布、独立性与卷积 | 17 幅完成，累计 51 幅 |
| 4 | 052—068 | 期望、方差、协方差、大数定律与中心极限定理 | 待制作 |
| 5 | 069—084 | 样本、抽样分布、点估计、区间估计 | 待制作 |
| 6 | 085—100 | 假设检验、两类错误、检验功效、拟合优度与线性回归 | 待制作 |

## 编译和核验

在本目录执行：

    python3 scripts/check_atlas.py
    TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex

编译使用 XeLaTeX、TikZ、共享 ElegantBook 4.7 模板和 Noto CJK 字体。未安装 Noto CJK 时，主稿使用 Fandol。图号、源文件、概率值和逐页检查见 [质检台账](quality-check.md)。
