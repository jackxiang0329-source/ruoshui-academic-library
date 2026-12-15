# 2024年国家电网招聘考试必刷2000题 · LaTeX重排版

依据用户提供的 EPUB 转制。保留原书作者、出版社、版权信息、前言、题库和解析顺序；采用 ctexbook 中文书籍模板，A4 版式。

## 编译

安装 TeX Live（含 XeLaTeX、ctex、amsmath 等）及 Noto Serif CJK SC、Noto Sans CJK SC 字体（本项目不附字体文件）。在解压后的项目根目录运行：

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可使用 `latexmk -xelatex main.tex`。编译结果为 main.pdf。正文合并为五个 TeX 文件（含前置页），与 main.tex 合计六个 TeX 文件；图片位于 images/。下述编译与转换统计来自合并前工程。

## 转换与核对

| 模块 | 题目 | 解析 |
|---|---:|---:|
| 电路 | 374 | 374 |
| 电机学 | 208 | 208 |
| 电力系统分析 | 397 | 397 |
| 继电保护 | 383 | 383 |
| 高电压技术 | 322 | 322 |
| 电气设备及主系统 | 239 | 239 |
| 电力电子 | 140 | 140 |
| 合计 | 2063 | 2063 |

- 618 个带有 LaTeX 描述的 SVG 公式转为可编辑公式；无描述的 1 个 SVG 转为 PDF 图像。
- 原始 JPG 图像内容均保留在图片目录（包括原封面、二维码和公式图片）；完全相同的文件复用同一图片路径。正文引用 794 次图片（含无描述 SVG 转成的 PDF）；新封面为重新设计的文字封面。
- 66 处紧邻空选项标签的 SVG 公式按相邻关系归入选项；此操作依据源文件结构，并未逐式人工验证。
- 高电压技术单选题第 88 题从上一题 D 选项末尾拆分，核对后各模块题目与解析编号数量一致。
- 原 EPUB 中已有的脱离正文的公式、孤立字符、疑似缺项或原书答案错误，未作全面数学复审，也未臆造补齐。JPG 形式的公式尚未全部转为可编辑 LaTeX。
- XeLaTeX 连续两次编译成功；最后一次日志无错误、缺字及 Overfull 警告。PDF 为 641 页，目录及书签可用。抽样渲染核对封面、题库和解析页，未逐页人工校对。

合并后再次使用 latexmk（XeLaTeX）实编通过，仍为 641 页；最终日志无错误、缺字或 Overfull 警告。

## 图片去重（2026-12-14）

`images/image_177.jpg` 与 `images/image_018.jpg` 的 Git blob SHA 完全相同（`eccfbe00b2bc8312a8a2e9dd106ca1f31b1c5a78`，36599 字节）。正文唯一一处旧路径引用改用 `images/image_018.jpg`，图像内容、尺寸参数、题号、公式、解析及其他正文不变。原路径可从[整理前固定提交](https://github.com/jackxiang0329-source/ruoshui-electrical-electronics/blob/d69d699fe69df53c5a9f25b5268180c5e0c67d5c/04-exercises-review/01-state-grid-2024/images/image_177.jpg)恢复。以下历史构建成绩不能代替本次提交的重新编译结果。
