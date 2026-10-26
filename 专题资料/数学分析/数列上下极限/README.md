# 数学分析中的数列上下极限

A4 中文数学讲义。项目采用随附的自包含 Elegant 风格类文件 `elegantbook.cls`（不是官方 ElegantBook）。

## 文件

- [PDF 正式讲义](./数学分析中的数列上下极限.pdf)（16 页）
- [XeLaTeX 主源码](./数学分析中的数列上下极限.tex)
- [编译模板类文件](./elegantbook.cls)

PDF 已作为二进制文件直接纳入本仓库，与交付版的 Git 对象哈希一致。

## 编译

需有 XeLaTeX、latexmk、ctex、TikZ、tcolorbox、cleveref，以及 Noto Serif、Noto Serif CJK SC、Noto Sans CJK SC、Lato 等字体。将以上三个文件放在同一文件夹，执行：

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error '数学分析中的数列上下极限.tex'
```

讲义包含数列上下极限定义与子列刻画、运算法则、根值—比值和广义斯托尔茨不等式，以及教材第 4、5 题的完整证明。全书使用 45° 居中水印：“公众号：三千弱水杂谈”。
