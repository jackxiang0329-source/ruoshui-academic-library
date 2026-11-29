# Arnaudiès–Fraysse《数学教程》四卷（中文重构）

原著：Jean-Marie Arnaudiès、Henri Fraysse，Dunod。以用户提供的法文 MinerU Markdown 为核对依据，不将 OCR 直接当作中文主稿。每卷仅集中维护一份 main.tex；保留原章节及习题编号，所有公式采用 LaTeX，使用 ElegantBook 和 XeLaTeX。当前为未定稿。

| 卷 | 原书名 | ISBN | 中文主稿 | 已写完整编号题 |
|---|---|---|---|---:|
| 1 | Algèbre | 2-04-016450-2 | [代数](vol1/main.tex) | 8 |
| 2 | Analyse | 2-04-016501-0 | [分析](vol2/main.tex) | 5 |
| 3 | Compléments d'analyse | 2-04-016525-8 | [分析补编](vol3/main.tex) | 3 |
| 4 | Algèbre bilinéaire et géométrie | 2-04-016550-9 | [双线性代数与几何](vol4/main.tex) | 6 |

[进度、勘误和来源定位](progress.md)。编译：在各卷目录运行 `xelatex -halt-on-error main.tex` 两次，需安装 ElegantBook 与中文字体；实际编译尚未验收。后续直接续写主稿，不新增分批章节文件。

## 法文原始材料（完整归档）

[13份原始MD（1–2487页）](source-fr/)已逐字节校验，89,908行，7,093,108字节，13/13 Git blob SHA与上传附件一致。卷界及校验值见[进度台账](progress.md#法文原始材料定位按卷)。保留上传分段，避免重复整卷文件。原始图片文件不在上传MD内，192处图片引用仍待原图核对。

## 法文配套解答原始材料（完整归档）

[10份配套解答MD（1–1863页）](solutions-source-fr/)已完整入库，69119行、4434667字节，10/10 Git blob SHA与原附件一致。作者为 Jean-Marie Arnaudiès、Pierre Delezoide、Henri Fraysse，四卷ISBN、卷界与校验清单见[进度台账](progress.md)。80处图片引用保留，原图文件待补。教材与解答合计23份、4350个合订页、159027行；中文主稿及正式编译验收状态不变。
