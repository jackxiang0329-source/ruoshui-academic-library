# 复变函数 · TikZ 百图

三千弱水 · ElegantBook 4.7。按大学复变函数的常见教学顺序编排，每幅图附独立、可编辑的 TikZ 源码和数学图注。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001—017 | 复平面、复数运算、方根与基本映射 | 17 幅完成 |
| 2 | 018—034 | 极限、连续性、复导数、柯西–黎曼方程与初等函数 | 17 幅完成 |
| 3 | 035—051 | 曲线积分、柯西积分定理与柯西积分公式 | 17 幅完成 |
| 4 | 052—068 | 幂级数、泰勒级数、洛朗级数与收敛域 | 17 幅完成 |
| 5 | 069—084 | 孤立奇点、留数、辐角原理及积分应用 | 16 幅完成 |
| 6 | 085—100 | 保角映射、分式线性变换、分支与综合作图 | 16 幅完成 |

## 编译与质检

在本项目目录执行以下命令。

    python3 scripts/check_atlas.py
    TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex

编译使用 XeLaTeX、TikZ 和仓库共享的 ElegantBook 4.7 模板。中文优先使用 Noto CJK，未安装时使用 Fandol。见 [逐图质检记录](quality-check.md)。
