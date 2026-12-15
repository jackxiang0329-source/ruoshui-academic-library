# 沙努埃尔猜想：从基础到证明

本科生基础导读与中文教学型译读本。原文署名 OpenAI，日期 2026 年 12 月 9 日。保留原论文定理、引理、命题编号及参考文献；本稿不是逐句全译，原论文所依赖的高级算术结果尚未独立核验。

## 编译

- 主文件：`main.tex`（包含封面 TikZ、目录、正文及参考文献）。
- 使用 XeLaTeX；需要 TeX Live 的 CTeX、AMS 数学宏包、NewTX Math、TikZ、tcolorbox 等宏包。
- 系统字体：Liberation Serif、Liberation Sans、Noto Serif CJK SC、Noto Sans CJK SC、AR PL KaitiM GB（包含源码指定的粗体）。

```sh
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

## 本次验收

2026-12-13：上传前使用原始源码进行两轮 XeLaTeX 编译，生成 47 页、190 mm × 260 mm PDF。未发现 Overfull/Underfull 盒警告或缺字警告；存在 xeCJK 字族重定义提示。源码 Git blob SHA：`ee77c070397f0090b6122d36a3727f289568e2bf`。

PDF 属于构建产物，本次仅提交编译源码及说明。
