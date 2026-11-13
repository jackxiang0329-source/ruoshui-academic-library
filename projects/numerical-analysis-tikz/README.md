# 数值分析 · TikZ 百图

三千弱水 · ElegantBook 4.7。每幅图配有独立 TikZ 源文件、数学图注和复核说明。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001–017 | 浮点误差、数值微分、非线性方程求根 | 17 幅完成 |
| 2 | 018–034 | 多项式插值、分段插值与三次样条 | 17 幅完成 |
| 3 | 035–051 | 最小二乘、正交逼近与数值积分 | 17 幅完成 |
| 4 | 052–068 | 线性方程组、矩阵分解与迭代法 | 17 幅完成 |
| 5 | 069–084 | 特征值计算、奇异值与敏感性 | 16 幅完成 |
| 6 | 085–100 | 常微分方程初值问题、稳定性与刚性 | 16 幅完成 |

## 编译与质检

安装包含中文支持、TikZ 与 newtx 的 TeX Live，并安装 Noto CJK 或使用 TeX Live 的 Fandol 字体。保留压缩包内项目和模板的相对目录结构，在 projects/numerical-analysis-tikz 目录执行以下命令。

~~~sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

生成文件为 main.pdf。逐图复核见 [quality-check.md](quality-check.md)。
