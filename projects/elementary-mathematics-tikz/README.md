# 初等数学 · TikZ 百图

三千弱水 · ElegantBook 4.7。面向初高中衔接与复习，100 幅可编辑矢量图配中文图注与逐图复核。

| 图号 | 主题 |
|---|---|
| 001–010 | 数轴、分数与数的表示 |
| 011–020 | 整数、根式与代数恒等式 |
| 021–030 | 方程、方程组与解的检验 |
| 031–040 | 不等式、区间与基本估计 |
| 041–050 | 函数、直线与二次函数 |
| 051–060 | 幂、指数、对数与复合 |
| 061–070 | 三角形、相似与多边形 |
| 071–080 | 圆、坐标几何与几何变换 |
| 081–090 | 三角函数与解三角形 |
| 091–100 | 数列、计数、概率与综合应用 |

## 编译与质检

保留仓库目录结构，使用含中文支持、TikZ 与 newtx 的 TeX Live。进入本目录后执行：

~~~sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

生成文件为 main.pdf。核对依据见 [逐图复核](quality-check.md)。
