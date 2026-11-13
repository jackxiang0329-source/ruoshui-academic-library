# 数学千图：从数与形到模型

三千弱水数学百图系列的总合订本，收录十一专题、每专题 100 幅原创 TikZ 图。合编采用连续页码、总目录、专题章目录与三级 PDF 书签。引用图时请写明专题和图号。

## 编译

在本目录中运行下列命令。需要 Python 3.8+、XeLaTeX、latexmk、CTeX、TikZ、PGFPlots 及 Noto CJK 或 Fandol 中文字体。

```bash
python3 assemble.py
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex

python3 review_rows.py
latexmk -xelatex -interaction=nonstopmode -halt-on-error review.tex
```

编译生成的阅读版为 main.pdf，质检与逐图核验索引为 review.pdf。中间稿位于 _generated/。主稿直接引用相邻专题的图源，合编修订通过 assemble.py 应用。修改专题图源后，重新运行上述命令即可更新图册。

