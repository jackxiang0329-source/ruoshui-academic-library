# 英文解题书籍合订03（含中文译解本）

6份上传原始Markdown，文件名标称5本、合订页段1–1061；实际识别到3本英文资料和1本中文译解本，共4个书目版本，未发现可独立确认的第五本。不凭文件名虚增书目。35,483个LF分隔行（含末尾空行）、2,140,773字节，111处图片引用标记。6/6 Git blob SHA与上传原件字节一致。中英文跨书文件共存，因此采用source-original统一保存，原文只存一次。

| 书目 | 作者/编译者 | 语言 | 原文行数 |
|---|---|---|---:|
| [The Math Problems Notebook](boju-funar-math-problems-notebook/README.md) | Valentin Boju、Louis Funar | 英文 | 9223 |
| [The Otto Dunkel Memorial Problem Book](eves-starke-otto-dunkel-memorial/README.md) | Howard Eves、E. P. Starke（编） | 英文 | 3242 |
| [The Wohascum County Problem Book](gilbert-krusemeyer-larson-wohascum/README.md) | George T. Gilbert、Mark I. Krusemeyer、Loren C. Larson | 英文 | 7381 |
| [国际最佳数学征解问题分析](international-best-math-problems-zh/README.md) | 陈湘能、黄汉侠等（译）；原题选自 Howard Eves、E. P. Starke 编的四百个最佳问题 | 中文 | 15637 |

分界：第二本201–400 L1800；第三本201–400 L5042（封面图）；第四本401–600 L5647（译者前言）。书间空行归前书。原件可能包含OCR遗漏；第五本是否缺失须对原PDF核实。英文Dunkel选题与中文译解本共享题源，不能直接相加计算独立题量。

## 原始文件校验

| 合订页段 | LF分隔行 | UTF-8字节 | 图片标记 | Git blob SHA |
|---|---:|---:|---:|---|
| [0001-0200](source-original/pages-0001-0200.md) | 7424 | 557757 | 21 | `2a15c068d6fee83b1818280dae4815f821ef4430` |
| [0201-0400](source-original/pages-0201-0400.md) | 6776 | 428590 | 23 | `1cc605bb948ff873d4537201f54cc207db26f5d0` |
| [0401-0600](source-original/pages-0401-0600.md) | 6349 | 365614 | 57 | `97f318acd101e9c62404b77219ab8333f2b747c2` |
| [0601-0800](source-original/pages-0601-0800.md) | 6486 | 338894 | 3 | `32b6fc269f4078c592155b615570a2c3686dccd7` |
| [0801-1000](source-original/pages-0801-1000.md) | 6527 | 343156 | 7 | `3b65298c0f365e47e9a8825c3387f6d0787bb15c` |
| [1001-1061](source-original/pages-1001-1061.md) | 1921 | 106762 | 0 | `7d8bf56aef97fe491a094f7650a6ce56742301f2` |
| 合计 | 35483 | 2140773 | 111 | 6/6一致 |

## 质检范围

仅验收所提供MD原字节、分书和章节定位，不代表原PDF逐页完整。第一份八处特殊控制字符按原始字节还原，第二份保留末尾换行；原始LaTeX、图片引用、版权信息均不改写。原PDF及独立图像未提供，OCR污染、缺页、数学复审、英译中正文重构、现有中文稿排版及ElegantBook/XeLaTeX正式编译待开展。限授权的私有资料使用。不重复归档。
