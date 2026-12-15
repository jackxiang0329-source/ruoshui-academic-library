同济高等数学（第八版）系统复习讲义 V6.0
整理：三千弱水杂谈

主文件：gaoshu_notes.tex；topics/ 为专题与公式速查，advanced/ 为进阶与跨章综合，deep/ch01.tex 至 ch12.tex 为本轮深化专题。模板为 ElegantBook 4.7；elegantbook.cls 为原始类，elegantbook-local.cls 为字体兼容版。封面图本地化；水印、框架图及数学图均为 LaTeX/TikZ。
编译命令（TeX Live，XeLaTeX/Biber）：
  xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
  biber gaoshu_notes
  xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
  xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
在干净目录执行，复编译期间保留上一次通过 PDF 解析检查的产物，避免中断后覆盖有效 PDF。

本轮：12 个深化专题、14 个理论框、36 个例题解析模块、12 道自测附解答、1 张积分区域坐标变换 TikZ 图。原 12 章 82 节、12 张章节知识框架图及水印保留。累计 309 个例题模块、132 道自测与训练题（沿用上一版统计口径）。实际 142 页；约 300 页目标仍未达到。
质量检查：干净目录 XeLaTeX/Biber/XeLaTeX 两次成功；末次日志无编译错误、缺字、Overfull 或 LaTeX/Package Warning，有三处 Underfull hbox 提示。前一次编译链被执行超时中断，清理辅助文件后重新完整编译。Poppler PDF 全文提取通过；抽查第 18 和 111 页（含水印及新增图）。新增数学内容按教材章节独立撰写，非教材原题逐字复制。对新增例题结论做了手工验算，未完成原教材逐页校勘和全书独立审校。
