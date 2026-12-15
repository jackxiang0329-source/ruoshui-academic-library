# 数学分析（第3版）

Xavier Gourdon 原著。原名 Analyse — Les maths en tête；Ellipses，2020，ISBN 9782340038561。

本工程沿用数学分析仓库统一标准：法文来源仅供合法授权范围内的私有学习及审校，中文重构保留原题定位，详解独立验证，不公开分发。

[中文主稿](main.tex) · [进度及质检台账](progress.md)

第一章拓扑，第1.6节度量空间全部5道编号习题，题面和独立详解。第1.1–1.5节理论、后续章节尚未逐段重构。

来源文件：[source-fr/01.md](source-fr/01.md) · [source-fr/02.md](source-fr/02.md) · [source-fr/03.md](source-fr/03.md)

采用官方 ElegantBook 4.7 及 XeLaTeX，安装中文字体与仓库统一依赖后在本目录执行两次 `xelatex -halt-on-error -interaction=nonstopmode main.tex`。本轮仅完成静态检查，未定位 elegantbook.cls，未生成正式PDF。
