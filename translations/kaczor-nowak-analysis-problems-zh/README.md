# Kaczor–Nowak《数学分析中的问题》（三卷法文版中文题解）

原著：Wieslawa J. Kaczor、Maria T. Nowak；法文译者 Éric Kouris；法文版 EDP Sciences，2008。仅在合法授权范围内用于私有学习整理，未经授权不得公开发布原文或译稿。

| 卷 | 书名 | ISBN（法文版） | 中文主稿 | 法文来源 | 已写入题解 |
|---|---|---|---|---|---|
| I | 实数、数列与级数 | 978-2-7598-0058-2 | [main.tex](vol1/main.tex) | [source-fr.md](vol1/source-fr.md) | I.1.1—I.1.12 |
| II | 连续性与微分 | 978-2-86883-0086-5 | [main.tex](vol2/main.tex) | [source-fr.md](vol2/source-fr.md) | I.1.1—I.1.10 |
| III | 积分 | 978-2-7598-0087-2 | [main.tex](vol3/main.tex) | [source-fr.md](vol3/source-fr.md) | I.1.1—I.1.8 |

来源为 2026-11-29 用户提供的六份 MinerU Markdown，按实际扉页切分合并，非六本独立书。每卷仅维护一个中文 main.tex 与一份法文 source-fr.md；不再复制来源或新增逐题文件。后续优先中文正文重构、逐题数学复审、详解、排版、编译纠错；外文原始来源只作对照。

## 编译
采用仓库统一的官方 ElegantBook 4.7、XeLaTeX、中文字体及相关依赖。安装依赖后进入对应卷目录执行：
```sh
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```
当前主稿为首批题解，不是完整译本。正式编译、PDF 视觉验收及原图恢复尚未完成，详见[进度及质检](progress.md)。
