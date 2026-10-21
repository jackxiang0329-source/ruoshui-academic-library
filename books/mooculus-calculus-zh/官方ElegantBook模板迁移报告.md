# 官方 ElegantBook 模板迁移核验报告

## 模板来源与修改边界
- 官方源：ElegantLaTeX/ElegantBook，`elegantbook.cls` v4.7（文件声明日期 2026-05-01）
- 官方原件 SHA256：`2f8887f8424e79bd385dc0ef9b5d06e9b5275ef47c4f294d398bccd379aa7802`，原封不动另存为 `elegantbook_upstream_original.cls`。
- 使用中的 `elegantbook.cls` 仅对官方原件中的一处西文字体声明进行本机适配：原版依赖 `texgyreheros-*.otf`，当前 TeX 环境未安装该字形文件，因此替换为开源 `Liberation Sans`，**其余原版类定义保持原样**。因此这是“基于官方 ElegantBook 类的字体适配迁移版”，而非逐字未改的类文件。
- `elegant_translation_compat.sty` 为本译本额外宏包，定义原排版中的题目、例题和插图命令，未替换官方排版类。

## 验证
- 引擎：XeLaTeX；文档 144 页、A4（595.28×841.89 pt）。
- 首轮编译及目录稳定复编成功；添加 xurl 后又完成两次成功编译，页数稳定为 144。
- 最终 LaTeX 日志无 `Overfull \hbox` 和未定义交叉引用警告。
- 书中正文仍含原 0—15 章、各章答案、集中勘误和 41 节 612 题的覆盖对照表。此数目是根据上一轮课程版本对照清单核查的，非重新逐字重翻。
- 原兼容版 166 页；迁移版 144 页，页数差异由官方模板布局引起，不可据此判断内容增删。

## 构建
在根目录运行 `bash build.sh`。需 XeLaTeX、ctex、biblatex、tcolorbox、xurl 等 TeX Live 软件包及 Noto CJK 字体、Liberation Sans 字体。保留 `elegantbook_upstream_original.cls` 供溯源；根目录 `elegantbook.cls` 是仅更换字体声明的编译版本。

## 审校边界
迁移检查只证明本版能编译与基本章节存在，不代表逐页、逐图、逐式完成出版级校对。正文数学内容保持此前数学校订版，仍有独立阅读校对的必要。

## GitHub Actions 字体适配更新（严格质检第3轮）
原 CI 在编译时缺少官方类中的 `TeXGyreTermesX-*.otf`（属于额外字体依赖）。为避免 CI 安装超大字体合集，字体适配版 `elegantbook.cls` 继续使用 Liberation Sans 作为无衬线字体，并将西文正文字体从 `TeXGyreTermesX` 改为发行版提供的 `Liberation Serif`。
**官方 `elegantbook_upstream_original.cls` 保持不变**，数学、章节、结构和颜色定义均未改动。此项变动在临时 XeLaTeX 两轮复编时保持 **144 页 A4**，无溢出警告；远程 CI 仍须以实际运行结论为准。
