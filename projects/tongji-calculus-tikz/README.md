# 高等数学·TikZ 百幅图形图谱（6 批）

按同济版《高等数学》的知识结构，**独立创作**约 100 幅数学矢量示意图。它们不是特定版本原书的图号/页码逐张复刻；未对照特定版次原图之前，不声称“与原图完全一致”。

- 模板：仓库现有官方 **ElegantBook 4.7**（`../../templates/elegantbook/elegantbook.cls`），A4/XeLaTeX。
- 矢量绘图：TikZ；可选 PGFPlots 支持曲面图。每张图有独立 `figures/*.tex`，可以插入其他教材。
- 本目录为**独立教学插图项目**，不改动既有译著，不假称同济版教材的授权翻印本。
- 已录入：**第 1—5 批，共 84/100 幅**；尚余 16 幅。第 5 批重积分、曲线积分与曲面积分的 **16/16** 份独立 TikZ 源码已接入 ElegantBook 4.7 主稿。PDF 及逐图视觉验收仍以实际成功构建与检查证据为准。

## 六批计划

| 批次 | 图号 | 内容 | 状态 |
|---|---|---|---|
| 1 | 001–017 | 函数、极限与连续 | 源码已录入，排版验收待 CI |
| 2 | 018–034 | 导数、微分、中值定理与泰勒公式 | 源码已录入，数学核验与 PDF 排版复核进行中 |
| 3 | 035–051 | 不定积分、定积分、面积、体积、弧长与反常积分 | 源码已录入，数学/结构核验进行中，PDF 待验收 |
| 4 | 052–068 | 空间解析几何、二次曲面与多元函数微分学 | 已录入 17 幅；源码与数学检查进行中，PDF 待验收 |
| 5 | 069–084 | 重积分、曲线积分、曲面积分、格林/高斯/斯托克斯公式 | 已录入 16 幅；源码与数学核验进行中，PDF 待验收 |
| 6 | 085–100 | 无穷级数与微分方程 | 未开始 |

## 编译

在本目录执行：

```bash
export TEXINPUTS="../../templates/elegantbook//:${TEXINPUTS:-}"
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

或者在 GitHub Actions 中运行 `Tongji calculus TikZ atlas`。构建通过后可在工作流 Artifacts 中下载临时 PDF。**不将 PDF、ZIP 与 TeX 中间文件提交到 Git。**

## 复用插图

```latex
% 在本项目 main.tex 中：
\input{figures/11-squeeze-limit.tex}
```

独立复用时，应先定义本项目 `main.tex` 中的 `atlasaxis`、`atlascurve`、`atlascontrast`、`atlasguide` 样式及颜色。图形的数学含义、验算依据与待验项详见 [quality-check.md](quality-check.md)。

## 原始内容与核验边界

每幅图按对应主题核验定义域、坐标与空间投影、积分区域和上下限、雅可比、曲面方程、曲线/曲面定向、外法向与环流方向、积分数值和微分恒等式、文字标注、LaTeX 编译和 PDF 裁切情况。静态数学核查与真实 XeLaTeX/PDF 视觉验收分别记录，不互相替代。
