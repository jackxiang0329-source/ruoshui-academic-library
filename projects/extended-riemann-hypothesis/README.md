# 扩展黎曼猜想：基础与证明导读

## 内容与进度

本项目依据用户提供的 145 页英文文稿 *The extended Riemann hypothesis for Dedekind zeta functions* 整理中文数学讲义。第六版共 93 页，保留八讲本科前置知识，累计补充十六个算例；原文第 1—8 节为详细教学型译读，第 9—20 节及附录仍为提纲式译读，含核查清单及扩充参考文献。

**当前为第六批研读稿，不是完整逐段翻译。** 原文所声称的证明以及 [ATG]、[Geom]、[ACH] 等依赖文献尚未独立核验；不能将本讲义作为相关猜想已获数学界认可的依据。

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

第 3—8 节（原文第 19—62 页，第9节标题前）已经展开详细译读，下一轮优先精译第 9 节（Frobenius 与乘积压强），再依次推进第 10—20 节及附录。对每个原文命题、证明和编号公式进行对照核验。

## 第二版验收（2026-12-13）

- 第 3 节六个小节详细译读；保留定理 3.1、定义 3.2、引理 3.3、命题 3.4、引理 3.5 以及编号公式 (3.1)—(3.10)。
- 新增三个算例与六条参考文献；保留既有版式。
- 两轮 XeLaTeX 编译成功，40 页 PDF，未出现 Overfull/Underfull 或缺字警告，仅有 xeCJK 字族重定义提示。抽查目录和新增章关键页面。
- 源码 Git blob SHA：`25940ac1243fddccaac54bed55ac86d5b16e2e8f`。
- [项目总指令](PROJECT_INSTRUCTIONS.md)；[第二轮翻译与审校记录](AUDIT_ROUND_02.md)。
- 未完成专业逐句译审或外部定理独立核验；第 4—20 节与附录仍待完整精译。PDF 不入库。

## 第三版验收（2026-12-13）

- 第4—5节共九小节详细译读，保留13个编号公式及10项编号陈述；新增四个前置算例、两条文献。
- 两轮 XeLaTeX 编译成功，57 页 PDF；最终日志无 Overfull/Underfull 或缺字警告，仍有非致命 xeCJK 字族重定义提示。
- 已抽查新增正文、长公式、目录及主要证明页面。
- 源码 Git blob SHA：`fe25f6800de86d20adf6055eaa554bedb4975021`。
- [第三轮翻译与审校记录](AUDIT_ROUND_03.md)。未完成全文逐句译审或独立证明核验；PDF 不入库。

## 第四版验收（2026-12-13）

- 第6节四小节详细译读，保留六项编号陈述及公式 (6.1)—(6.3)；新增三个前置算例、一幅 TikZ 图及三条文献。
- 实际多轮 XeLaTeX 编译，最终两轮成功，67页；最终日志无 Overfull/Underfull 或缺字警告，仅有非致命 xeCJK 字族重定义提示。
- 已渲染抽查新增正文、目录、图示和文献页；本轮修复长文献标签溢出。
- 源码 Git blob SHA：`0c1ef8f83502f3b290af691e124d4edb9f07d817`。
- [第四轮翻译与审校记录](AUDIT_ROUND_04.md)。第7—20节及附录仍待详细精译，外部依赖及论文主定理尚未独立核验。PDF 不入库。

## 第五版验收（2026-12-13）

- 第7节七小节详细译读，保留14项编号陈述及3个编号公式；重绘图7.1，新增三个前置算例和两条文献。
- 四轮 XeLaTeX 实际编译，最终连续两轮成功，84页；最终日志无 Overfull/Underfull 或缺字警告，仅有非致命 xeCJK 字族重定义提示。
- 实际复核35组弱分拆、3组高精度积分、1项符号恒等式及16组图秩差；已渲染抽查新增章节。
- 源码 Git blob SHA：`12b50b4aed5868e6846838889e1cd8a866754362`。
- [第五轮翻译与审校记录](AUDIT_ROUND_05.md)。第8—20节及附录尚待精译，外部依赖及论文主定理尚未独立核验；PDF 不入库。

## 第六版验收（2026-12-13）

- 第8节三个小节详细译读，保留4项编号陈述及公式(8.1)、(8.2)；新增三个算例及一幅TikZ示意图。
- 四轮XeLaTeX实际编译，最终连续两轮成功，93页；最终日志无Overfull/Underfull、缺字或交叉引用重编译警告，仅有非致命xeCJK字族重定义提示。
- 实际复核15组壳层积分、5组Vandermonde矩阵、28组Frobenius恒等式及11组正部恒等式；渲染检查新增章，修复图与图注跨页。
- 源码Git blob SHA：`64cf00b430134a9fbfab7869822fc496a625a305`。
- [第六轮翻译与审校记录](AUDIT_ROUND_06.md)。第9—20节及附录仍待详细精译；未完成全文逐句终审或独立证明核验，PDF不入库。
