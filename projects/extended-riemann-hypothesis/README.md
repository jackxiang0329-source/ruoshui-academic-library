# 扩展黎曼猜想：基础与证明导读

## 内容与进度

本项目依据用户提供的 145 页英文文稿 *The extended Riemann hypothesis for Dedekind zeta functions* 整理中文数学讲义。第二版共 40 页，保留八讲本科前置知识并补充三个算例；原文第 1—3 节为详细教学型译读，第 4—20 节及附录仍为提纲式译读，含核查清单及扩充参考文献。

**当前为第二批研读稿，不是完整逐段翻译。** 原文所声称的证明以及 [ATG]、[Geom]、[ACH] 等依赖文献尚未独立核验；不能将本讲义作为相关猜想已获数学界认可的依据。

## 编译

主文件 `main.tex` 自包含封面 TikZ、目录、正文、公式和主要参考文献。使用 XeLaTeX；需要 TeX Live、CTeX、AMS 数学宏包、NewTX Math、TikZ、tcolorbox 等，以及 Liberation Serif、Liberation Sans、Noto Serif CJK SC、Noto Sans CJK SC、AR PL KaitiM GB 字体。

```sh
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

## 第一版验收（历史记录）

- 2026-12-13：两轮 XeLaTeX 编译成功，输出 29 页 PDF。
- 已检查封面、目录、关键公式和正文的页面渲染；最终编译未出现 Overfull/Underfull 或缺字警告，存在非致命的 xeCJK 字族重定义提示。
- 源码 Git blob SHA：`bb9b6311eb19cc75a9f7c9a282765159810796b5`。
- 本次提交源码及说明；PDF 为构建产物，不随源码入库。

## 后续精译顺序

第 3 节（原文第 19—26 页）已经展开详细译读，下一轮优先精译第 4 节（张量泛函与乘积公式）和第 5 节（算术上界、几何下界及合格性），再依次推进第 6—20 节及附录。对每个原文命题、证明和编号公式进行对照核验。

## 第二版验收（2026-12-13）

- 第 3 节六个小节详细译读；保留定理 3.1、定义 3.2、引理 3.3、命题 3.4、引理 3.5 以及编号公式 (3.1)—(3.10)。
- 新增三个算例与六条参考文献；保留既有版式。
- 两轮 XeLaTeX 编译成功，40 页 PDF，未出现 Overfull/Underfull 或缺字警告，仅有 xeCJK 字族重定义提示。抽查目录和新增章关键页面。
- 源码 Git blob SHA：`25940ac1243fddccaac54bed55ac86d5b16e2e8f`。
- [项目总指令](PROJECT_INSTRUCTIONS.md)；[第二轮翻译与审校记录](AUDIT_ROUND_02.md)。
- 未完成专业逐句译审或外部定理独立核验；第 4—20 节与附录仍待完整精译。PDF 不入库。
