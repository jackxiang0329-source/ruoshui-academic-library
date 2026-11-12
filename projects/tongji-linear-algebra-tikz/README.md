# 同济版线性代数 · TikZ 百图图谱

## 项目说明

以同济版《线性代数》的核心知识体系为主线，使用 ElegantBook 4.7、TikZ 和 PGFPlots 绘制 **100 幅原创、可编辑、可复编译的数学图形**。独立目录与已迁入同一讲义仓库的高等数学百图项目并列。此作品并非指定版次教材原图的逐幅复刻。

## 六批绘制计划

| 批次 | 图号 | 内容 | 状态 |
|---|---|---|---|
| 第 1/6 批 | 001—017 | 行列式有向面积、线性方程组、矩阵几何变换、消元 | **17/17 源码已提交，本地 8 页 PDF 编译通过，印前终检待完成** |
| 第 2/6 批 | 018—034 | 矩阵运算、伴随矩阵、逆矩阵及其几何性质 | **17/17 已提交；本地 XeLaTeX 成功编译，累计 34 图 / 14 页 PDF** |
| 第 3/6 批 | 035—051 | 初等矩阵、秩、齐次与非齐次方程组 | 待开始 |
| 第 4/6 批 | 052—068 | 向量组、线性相关、基、坐标表示与正交化 | 待开始 |
| 第 5/6 批 | 069—084 | 特征值、特征向量、相似、对角化 | 待开始 |
| 第 6/6 批 | 085—100 | 二次型、实对称矩阵、正交变换、综合图例 | 待开始 |

## 构建与数学核查

主稿：main.tex。独立图形：figures/01-*.tex 至 figures/34-*.tex。数学脚本：scripts/check_atlas.py。质检台账：quality-check.md。共用模板：../../templates/elegantbook/。

从本项目目录运行：

    python3 scripts/check_atlas.py
    TEXINPUTS=".:../../templates/elegantbook//:" latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex

需要 XeLaTeX、TikZ、PGFPlots、ElegantBook 4.7，以及 Noto CJK 字体或 Fandol 字体。GitHub Actions 工作流文件为 .github/workflows/tongji-linear-algebra-tikz.yml，构建成功时上传 PDF 作为 CI 产物。

## 质量标准

每图必须同时核验公式、初值与边界、图形坐标和箭头、矩阵乘法顺序、源文件编号与图注、XeLaTeX 编译结果、PDF 页面文字/图形裁切。第一批源码已完成数学及结构检查，XeLaTeX 本地实际编译成功并生成 8 页 PDF，17 个图注和页面文字边界已核对；细小标签的印前放大审校、特定教材版次对应与 GitHub Actions 远端构建状态仍须独立核实。

## 第 2 批进展

2026-11-12：第 018—034 图已逐图提交，合订主稿扩展至 34 幅。重点区分矩阵的**列向量作用**、左乘初等矩阵对应的**行变换**、伴随矩阵恒等式、逆矩阵与复合变换的逆序。`scripts/check_atlas.py` 已采用精确有理数计算覆盖本批核心矩阵等式。本地 Python 精确检查与 XeLaTeX 已实际通过，生成累计 34 图、14 页的 A4 矢量 PDF；PDF 共 34 个不同图注，未发现文字越出页面矩形，最终编译日志无遗留 warning。逐页渲染完成总览，重点图形已放大复核；印前终审与远端 CI 结果仍需独立核查。
