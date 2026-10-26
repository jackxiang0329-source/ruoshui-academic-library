# 数学分析中的数列上下极限

A4 中文数学分析讲义，使用 XeLaTeX 和项目内的 `elegantbook.cls` 编译；该类文件是自包含的 Elegant 风格实现，并非官方 ElegantBook。

本目录包含：

- `数学分析中的数列上下极限.tex`：完整数学正文和 45° 斜体水印
- `elegantbook.cls`：独立编译所需的本地类文件
- `数学分析中的数列上下极限.pdf`：编译后的 16 页讲义（由 GitHub Actions 自动生成）

## 编译

需安装 XeLaTeX、latexmk、ctex、TikZ、tcolorbox、cleveref、Noto CJK / Noto Serif、Lato 等依赖。运行：

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error '数学分析中的数列上下极限.tex'
```

GitHub Actions 工作流 `.github/workflows/build-limsup-pdf.yml` 在源码或模板变更后编译 PDF，并提交到相同目录。

## 内容

数列上下极限定义与子列刻画、基本性质、运算法则、连续单调映射、根值—比值不等式、斯托尔茨不等式，以及教材第 4、5 题的证明。

水印：公众号：三千弱水杂谈。
