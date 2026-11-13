# 解析几何 · TikZ 百图

三千弱水 · ElegantBook 4.7。按大学解析几何常见教学顺序编排。每幅图有独立可编辑的 TikZ 源码、连续三位图号和数学图注。

| 批次 | 图号 | 主题 | 进度 |
|---|---|---|---|
| 1 | 001—017 | 空间坐标、向量及空间距离 | 17 幅完成 |
| 2 | 018—034 | 空间直线、平面方程与位置关系 | 17 幅完成，累计 34 幅 |
| 3 | 035—051 | 坐标变换、圆与椭圆 | 17 幅完成，累计 51 幅 |
| 4 | 052—068 | 双曲线、抛物线与一般二次曲线 | 17 幅完成，累计 68 幅 |
| 5 | 069—084 | 柱面、锥面、旋转曲面及二次曲面 | 16 幅完成，累计 84 幅 |
| 6 | 085—100 | 空间曲线、曲面截交与综合作图 | 16 幅完成，累计 100 幅 |

## 编译与质检

在本项目目录执行：

```bash
python3 scripts/check_atlas.py
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

编译使用 XeLaTeX、TikZ 和仓库共享的 ElegantBook 4.7 模板。中文优先使用 Noto CJK，未安装时使用 Fandol。逐图核验见 [质检记录](quality-check.md)。
