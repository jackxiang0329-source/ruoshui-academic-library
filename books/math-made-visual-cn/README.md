# 《数学可视化：用图像理解数学》中文版——第 8/8 轮完整工程

- 原著：Claudi Alsina 与 Roger B. Nelsen，*Math Made Visual: Creating Images for Understanding Mathematics*，MAA，2006。
- 纸张：A4；编译：XeLaTeX；文类：项目内的 ElegantBook 风格兼容实现（不是官方 ElegantBook）。
- `main.tex`：中文累计全书；`main_round8_only.tex`：参考文献、原著页码主题索引、作者资料说明。
- `chapters/`：引言、第 1—20 章、第二和第三部分，以及第八轮书后资料。
- `figures/`：250 组原书矢量图（209 幅正文图及 41 组答案图），所附源码已包含插图，可离线复编。
- `compile.sh`、`compile_round8_only.sh`、`compile_windows.bat`：三轮 XeLaTeX 编译脚本。
- `ROUND8_QA.md`：第八轮质检记录。

## 编译

Linux/macOS：运行 `./compile.sh` 或 `./compile_round8_only.sh`。Windows：运行 `compile_windows.bat`。安装 TeX Live/XeLaTeX 和 Noto CJK、Liberation 系列字体；无需联网下载原著。

## 关于书后资料

参考文献采用原文书目数据，确保可供检索而不因翻译失真；主题索引翻译词目、数字使用原著第 169—172 页的页码，并非本册页码。所提供的 190 页 PDF 没有目录列出的原著第 173 页作者简介，因此作者信息按前置题名页和引言资料整理，并明确注明原页缺失。

## 版权及状态

译稿用于个人学习、对照校订和排版研究，原书与其插图仍受原著权利保护。翻译完毕不等于逐题严格数学质检完毕。不得据此推定取得公开发布或再版授权。
