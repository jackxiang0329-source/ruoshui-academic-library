# 《数学可视化：用图像理解数学》第 7/8 轮

原书：Claudi Alsina、Roger B. Nelsen, *Math Made Visual: Creating Images for Understanding Mathematics*, Mathematical Association of America, 2006。

## 文件结构

- `main.tex`：前七轮累计源码（原书引言、第一部分第 1—20 章、第二部分和第三部分）。
- `main_round7_only.tex`：第七轮独立册源码，原书第三部分《挑战题的提示与解答》，印刷页码 143—160。
- `chapters/partIII.tex`：第七轮可编辑、逐章对应题号的中文译稿。
- `chapters/intro.tex`、`chapters/ch01.tex`—`ch20.tex`、`chapters/partII.tex`：前六轮章节源码。
- `figures/sol-*.pdf`：第七轮新提取的 41 组原版答案附图。`figures/fig-*.pdf` 是前六轮的 209 幅插图。
- `elegantbook.cls`：自包含的 ElegantBook **风格实现**，基于 `ctexbook`，并非 ElegantLaTeX 官方类文件。
- `compile.sh` 和 `compile_round7_only.sh`：三轮 XeLaTeX 编译脚本。
- `compile_windows.bat`：Windows 平台两册编译脚本。
- `ROUND7_QA.md`：质检记录。
- `extract_round7_figures.py`：仅为重做裁切时使用的辅助脚本，不是编译必需品。它需要额外提供原书 PDF，已提取的图片则不需要原书即可复编。

## 编译方法

在源码目录运行 `./compile_round7_only.sh` 和 `./compile.sh`（Linux/macOS），或双击 `compile_windows.bat`（Windows）。需要安装 XeLaTeX、ctex、TikZ、tcolorbox、amsmath、graphicx、fontspec 和 Noto CJK / Liberation 字体。

第七轮独立册预计为 23 页 A4，累计册预计为 169 页 A4。原书第三部分的图形答案和文字解答相互配合；一部分题目仅有图示、简短提示，译稿尊重原著，不将其假定为完整详证。

原书仍受版权保护，本文件供用户对照阅读、校订与个人使用，不代表取得商业传播、再版或公开发行授权。
