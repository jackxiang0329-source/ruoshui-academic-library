# 运筹学与数学建模 · TikZ 百图

三千弱水 · ElegantBook 4.7。共 100 幅独立矢量图，每幅配有中文图注和数学复核说明。算例为教学构造。

| 图号 | 主题 |
|---|---|
| 001–010 | 线性规划的几何与单纯形法 |
| 011–020 | 灵敏度分析与整数规划 |
| 021–030 | 运输、指派与选址 |
| 031–040 | 动态规划与离散组合优化 |
| 041–050 | 网络流、路径与项目管理 |
| 051–060 | 非线性、凸优化与数值迭代 |
| 061–070 | 库存、排队与随机系统 |
| 071–080 | 数据拟合、诊断与模型验证 |
| 081–090 | 机理模型与动态预测 |
| 091–100 | 综合建模案例与结果复核 |

## 编译与质检

安装含中文支持、TikZ、newtx 的 TeX Live，以及 Noto CJK 或 Fandol 字体。保留压缩包的目录结构，在 projects/operations-research-modeling-tikz 运行下列命令。

~~~sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

逐图复核见 [quality-check.md](quality-check.md)。
