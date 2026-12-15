# 常微分方程 · TikZ 百图

三千弱水 · ElegantBook 4.7。每幅图配有独立 TikZ 源文件、数学图注和复核说明。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001–017 | 一阶方程的方向场、初值问题与典型解法 | 17 幅完成 |
| 2 | 018–034 | 高阶线性方程、基解组、常系数与受迫振动 | 17 幅完成 |
| 3 | 035–051 | 线性方程组、矩阵指数与基本解矩阵 | 17 幅完成 |
| 4 | 052–068 | 平面自治系统、相图、零流线与稳定性 | 17 幅完成 |
| 5 | 069–084 | 周期轨道、极限环与局部分岔 | 16 幅完成 |
| 6 | 085–100 | 边值问题、格林函数与定性方法 | 16 幅完成 |

## 编译与质检

安装包含中文支持、TikZ 与 newtx 的 TeX Live，并安装 Noto CJK 或使用 TeX Live 的 Fandol 字体。保留压缩包内项目和模板的相对目录结构，在 projects/ordinary-differential-equations-tikz 目录执行以下命令。

~~~sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

生成文件为 main.pdf。逐图复核见 [quality-check.md](quality-check.md)。
