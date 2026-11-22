# 复旦微积分 A I · 两套期中试卷逐题详解

两套试卷合订，正文连续排版，封面仅一页。

## 文件

- `复旦微积分A1_期中试卷_合订详解.tex`：逐题详解主文档。
- `elegantstyle_compact.tex`：ElegantBook 风格排版、TikZ 封面和正文署名水印。
- `复旦微积分A1_期中试卷_合订详解.pdf`：使用 XeLaTeX 编译的 14 页 PDF。

## 编译

安装 XeLaTeX、CTeX、TikZ/tcolorbox、needspace、Noto 中文字体及 EB Garamond，然后执行：

```bash
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error 复旦微积分A1_期中试卷_合订详解.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error 复旦微积分A1_期中试卷_合订详解.tex
```

水印“公众号：三千弱水杂谈”在每页正文中轻透明显示，封面不受影响；可于 `elegantstyle_compact.tex` 中调整透明度、角度、字体大小。

试卷为扫描资料整理文本，遇到原题措辞歧义时以源试卷为依据核对。
