# 完全四边形八圆定理

《平面几何之美》独立专题。收录传统辅助线综合几何证明、复数证明、TikZ 矢量图及精确有理数验算程序。

## 文件

- `eight_circle_theorem.tex`：极简封面精排版原始 LaTeX 源码，含“三千弱水杂谈”水印。
- `quadrilateral_verify_v4.py`：精确有理数验算程序。

## 编译

完整工程的原题截图 `original_source.png` 为二进制附件，尚未随本次提交归档。请从原始工程压缩包取得该图片，放在本目录，再执行：

```sh
xelatex -interaction=nonstopmode -halt-on-error eight_circle_theorem.tex
xelatex -interaction=nonstopmode -halt-on-error eight_circle_theorem.tex
python3 quadrilateral_verify_v4.py
```

需要 XeLaTeX、CTeX、TikZ、Noto Serif CJK SC 和 Noto Sans CJK SC。编译生成的 PDF 尚未随本次提交归档。原书版本及页码未详。

## 验算

所选非退化构型中，24 个直径圆共有 32 个三重公共点与 6 个八重公共点；48 项中点关联均通过精确有理数验算。
