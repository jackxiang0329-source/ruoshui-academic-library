# 复旦微积分 A I · 两套期中试卷逐题详解

两套试卷合订，唯一封面，正文连续排版，带“公众号：三千弱水杂谈”浅色水印。

## 文件

- `复旦微积分A1_期中试卷_合订详解.tex`：逐题严格详解主文档。
- `elegantstyle_compact.tex`：XeLaTeX / CTeX 排版、TikZ 矢量封面和正文水印样式。
- `STRICT_AUDIT.md`：28 道主编号题目共 42 个子要求的逐项复核记录，含原题的条件歧义辨析。
- `check_math.py`：部分计算题的独立符号/数值复算脚本。
- `复旦微积分A1_期中试卷_合订详解.pdf`：编译完成的 14 页 A4 合订本（发布包内）。

## 编译

安装 XeLaTeX、CTeX、TikZ/tcolorbox、needspace、Noto CJK 字体及 EB Garamond，然后运行：

```bash
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error 复旦微积分A1_期中试卷_合订详解.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error 复旦微积分A1_期中试卷_合订详解.tex
```

## 严格性说明

原卷第一套第五大题第（2）小问对闭区间是否可退化未作明确限定。详解保留原题表述，给出必要的反例和严格成立的修正版：对每个非退化闭区间，能找到一点同时避开可数个无处稠密集；一般无法保证存在正长度的闭区间避开它们。详见 `STRICT_AUDIT.md`。

本版不是官方 `elegantbook.cls`，而是使用 XeLaTeX 自定义的 ElegantBook 风格排版。