# 离散数学 · TikZ 百图

三千弱水 · ElegantBook 4.7。每幅图均有独立 TikZ 源文件、中文图注和复核说明。

| 图号 | 主题 |
|---|---|
| 001–010 | 命题逻辑 |
| 011–020 | 谓词、量词与集合 |
| 021–030 | 关系、等价类与偏序 |
| 031–040 | 函数与有限集计数 |
| 041–050 | 容斥、递推与生成函数 |
| 051–060 | 图的表示、连通性与路径 |
| 061–070 | 树、生成树与搜索编码 |
| 071–080 | Euler 路、平面图与匹配 |
| 081–090 | 布尔代数、格与编码 |
| 091–100 | 有限状态机与形式语言 |

## 编译与质检

安装含中文支持、TikZ 和 newtx 的 TeX Live，并安装 Noto CJK 或使用 TeX Live 的 Fandol 字体。保留压缩包内的目录结构，从 projects/discrete-mathematics-tikz 目录运行以下命令。

~~~sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

编译产物为 main.pdf。逐图核对依据见 [quality-check.md](quality-check.md)。
