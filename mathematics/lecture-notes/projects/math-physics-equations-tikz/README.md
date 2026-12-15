# 数理方程 · TikZ 百图

三千弱水 · ElegantBook 4.7。本讲义按数学物理方程的教学顺序编排，每幅图配有独立 TikZ 源文件与数学图注。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001–017 | 方程分类、定解条件、一维波动与热传导 | 17 幅完成 |
| 2 | 018–034 | 分离变量、傅里叶展开与正交本征函数 | 17 幅完成 |
| 3 | 035–051 | 拉普拉斯方程、泊松方程、最大值原理与圆盘解 | 17 幅完成 |
| 4 | 052–068 | 基本解、格林函数、镜像法与积分表示 | 17 幅完成 |
| 5 | 069–084 | 高维波动、扩散和亥姆霍兹方程 | 16 幅完成 |
| 6 | 085–100 | 贝塞尔函数、勒让德函数及典型边值问题 | 16 幅完成 |

## 编译与质检

安装包含中文支持、TikZ 与 newtx 的 TeX Live，并安装 Noto CJK 或使用 TeX Live 的 Fandol 字体。保留压缩包内项目和模板的相对目录结构，在 `projects/math-physics-equations-tikz` 目录执行以下命令。

```sh
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

生成文件为 `main.pdf`。逐图复核和修订记录见 [quality-check.md](quality-check.md)。
