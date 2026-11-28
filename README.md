# 电工电子教材与讲义

参照复变函数仓库分类管理，资料仅供合法授权范围内学习与审校，保留原书版权信息。

| 分类 | 当前数量 |
|---|---:|
| 01 基础教材 | 0 |
| 02 进阶教材与专题 | 0 |
| 03 工程应用 | 0 |
| 04 习题解析与复习 | 1 |
| 05 英文教材与讲义 | 0 |

## 书目索引

- [《2024年国家电网招聘考试必刷2000题》](04-exercises-review/01-state-grid-2024/)：7个专业模块、2063道题及解析，独立 XeLaTeX 编译入口。

详见 [审校进度](PROGRESS.md)。新增资料按实际收录情况创建目录，不建立空目录占位。每书原则上最多六个 TeX 文件；原图独立存放。

## 编译

在书籍目录运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。需 TeX Live 和 Noto CJK 字体。GitHub Actions 配置见 `.github/workflows/latex.yml`。
