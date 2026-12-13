# 扩展黎曼猜想：基础与证明导读

## 内容与进度

本项目依据用户提供的 145 页英文文稿 *The extended Riemann hypothesis for Dedekind zeta functions* 整理中文数学讲义。第一版共 29 页，包含八讲本科前置知识、原文第 1—2 节详细教学型译读、第 3—20 节及附录提纲式译读、核查清单和部分主要参考文献。

**当前为第一批研读稿，不是完整逐段翻译。** 原文所声称的证明以及 [ATG]、[Geom]、[ACH] 等依赖文献尚未独立核验；不能将本讲义作为相关猜想已获数学界认可的依据。

## 编译

主文件 `main.tex` 自包含封面 TikZ、目录、正文、公式和主要参考文献。使用 XeLaTeX；需要 TeX Live、CTeX、AMS 数学宏包、NewTX Math、TikZ、tcolorbox 等，以及 Liberation Serif、Liberation Sans、Noto Serif CJK SC、Noto Sans CJK SC、AR PL KaitiM GB 字体。

```sh
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

## 本次验收

- 2026-12-13：两轮 XeLaTeX 编译成功，输出 29 页 PDF。
- 已检查封面、目录、关键公式和正文的页面渲染；最终编译未出现 Overfull/Underfull 或缺字警告，存在非致命的 xeCJK 字族重定义提示。
- 源码 Git blob SHA：`bb9b6311eb19cc75a9f7c9a282765159810796b5`。
- 本次提交源码及说明；PDF 为构建产物，不随源码入库。

## 后续精译顺序

依照原论文页码，优先完整译审第 3—5 节（素数超额及张量泛函），再逐节处理第 6—12 节算术上界、第 13—20 节几何构造和附录。对每个原文命题、证明和编号公式进行对照核验。
