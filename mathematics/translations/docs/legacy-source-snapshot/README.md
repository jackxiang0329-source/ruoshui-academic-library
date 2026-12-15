# math-book-translations

英文数学书中文翻译工程（elegantbook 模板），2026-10-22 从本地 `编译完毕\图书翻译` 建立私有备份。

## 内容

| 目录 | 说明 |
| --- | --- |
| `图书翻译/伽罗瓦理论导论【Hernandez-Laszlo】` | Hernandez、Laszlo《Introduction to Galois Theory》2024 中文译稿（ElegantBook 4.7）；六批中文初译已全部入库（原PDF第1—199页；第1—13章、前言、习题解答、15条参考文献与索引），ElegantBook 4.7；原图/数学严审/XeLaTeX与PDF验收尚未完成 |
| `图书翻译/数学分析原理【Rudin】` | Rudin《Principles of Mathematical Analysis》中译 |
| `图书翻译/zorich` | Zorich《数学分析》中译 |
| `图书翻译/数学分析中的问题与定理【波利亚】` | 波利亚《Problems and Theorems in Analysis》中译 |
| `图书翻译/数学分析习题集【Piotr Biler】` | Biler 习题集中译 |
| `图书翻译/精进数学分析能力【Ovidiu Furdui】` | Furdui 中译 |
| `图书翻译/哥德巴赫猜想：选论` | 哥德巴赫猜想选论中译 |
| `图书翻译/数论中未解决的问题` | 《Unsolved Problems in Number Theory》中译 |
| `图书翻译/未解决的数学问题`、`未解决的数论及几何问题` | 未解决问题汇编中译 |
| `图书翻译/分析的历史及若干问题` | 分析学史与问题中译 |
| `图书翻译/数学分析中的极限级数和连分数积分` | 极限、级数、连分数、积分专题中译 |
| `图书翻译/贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）/` | 贝尔科维奇题集（俄→中），原 `.pdf` 误命名目录已经更正（是文件夹） |

## 内嵌历史（bundle）

`图书翻译/贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）/` 原为独立 git 仓库（分支 `master`，末次提交 `5c8a972`，2026-09-01，"初始提交：五本俄罗斯数学竞赛讲义翻译源文件"）。
该 `.git` 已移出，历史完整打包为 `_history/贝尔科维奇_俄语翻译.bundle`（`--all`，self-contained）。

恢复历史：

```bash
git clone _history/贝尔科维奇_俄语翻译.bundle 贝尔科维奇
git -C 贝尔科维奇 log --oneline
```

## 2026-10-24 归类修订

- 贝尔科维奇项目：原误以 `.pdf` 结尾的**目录**已经改为普通项目目录，保留所有子文件及 Git 目录对象 SHA。
- Rudin 压缩包：已从 `图书翻译/` 顶层移入 `图书翻译/数学分析原理【Rudin】/归档压缩包/`；压缩包 SHA 不变。
- 原 `_history/*.bundle` 为 Git 历史归档，应完整保留，不能误当作普通图书 ZIP。
- **本地镜像必须先按照 [目录迁移记录](MIGRATION_2026-10-24.md) 更新**，不要用旧目录覆盖 GitHub 上的新分类。

相关：[数学成品 ZIP](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs) · [长期翻译源码](https://github.com/jackxiang0329-source/math_tran) · [题库](https://github.com/jackxiang0329-source/math-problem-bank)

## 与本地源目录的关系

源头仍是 `C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译完毕\图书翻译\`，本仓库是镜像。更新流程：源目录改动后 `robocopy` 回灌（排除 `.git`），再 `git add -A && git commit && git push`。
