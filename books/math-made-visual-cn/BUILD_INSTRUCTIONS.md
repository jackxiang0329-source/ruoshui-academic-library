# 编译说明及版本管理

1. 推荐安装 TeX Live（含 `xelatex`、`ctex`、`tikz`、`tcolorbox`、`hyperref` 等）及 `Noto Serif CJK SC`、`Noto Sans CJK SC`、Liberation 字体。
2. 当前压缩包已含 `figures/*.pdf`，不需要将原书 PDF 放入编译目录。
3. 执行 `./compile.sh`，将连续进行 3 次 XeLaTeX；生成 `main.pdf`。
4. 仅构建书后资料：`./compile_round8_only.sh`，生成 `main_round8_only.pdf`。
5. GitHub `math_tran` 按单书目录维护；不要把 `main.pdf`、历轮累计 PDF、ZIP 或原版 PDF 提交到 Git。若源码引用的矢量插图需要在线编译，需另行同步/授权这些必要资产；不可声称缺图工程能在线成功编译。
