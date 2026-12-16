# 三千弱水 · 综合学术文库

[统一目录与命名规范](docs/library-layout-standard.md)

本仓库为合并后的正式研发入口。各项目保留独立源码、书目、质量记录和构建入口；迁入不代表数学终审或实际编译通过。

## 内容导航

### 数学基础与专业学习

- [数学分析](mathematics/analysis/README.md)
- [线性代数与高等代数](mathematics/linear-algebra/README.md)
- [解析几何](mathematics/analytic-geometry/README.md)
- [复变函数](mathematics/complex-analysis/README.md)
- [概率统计](mathematics/probability-statistics/README.md)

### 讲义与译著

- [数学讲义与笔记](mathematics/lecture-notes/README.md)
- [数学译著](mathematics/translations/README.md)

### 物理与工程

- [统一物理资源库 · 物理译著](https://github.com/jackxiang0329-source/ruoshui-physics-bank/tree/main/translations)（唯一维护入口；[双语书目](https://github.com/jackxiang0329-source/ruoshui-physics-bank/blob/main/translations/CATALOG.md) · [图书项目](https://github.com/jackxiang0329-source/ruoshui-physics-bank/blob/main/translations/books/README.md) · [翻译流程](https://github.com/jackxiang0329-source/ruoshui-physics-bank/blob/main/translations/docs/translation-workflow.md) · [迁移审计](docs/migration-audit/ruoshui-physics-trans.txt) · [原迁移说明（固定快照）](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/afdefb52d541caa58e8eb8b4ada27532fad202ad/physics/translations/README.md)）
- [电工电子](engineering/electrical-electronics/README.md)

物理译著已迁入物理资源库，原目录1471个 blob 的对应路径在迁移时全部存在，其中1469个 SHA 一致；README 与增量构建脚本为目标库更新版。旧目录完整内容见[迁移前固定快照](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/d9c9f978cb24565f864f7403d020d09695a30c89/physics/translations)。本库不再保留空壳 `physics/translations/`，正式编译仍以目标库实际验收为准。

## 维护与审计

[容量报告](maintenance/capacity-report.md) · [迁移审计](docs/migration-audit/) · [研发指令](AGENTS.md)

## 统一研发与容量规范

- 优先维护本库现有项目，不重新创建已迁移的旧仓库或重复录入资料。
- 保留题源、原始附件、版权信息、历史审校记录和原 Git 历史；仅经核验后处置可再生产物。
- 800 MiB 为软上限（838,860,800 字节）；600 MiB 提示，700 MiB 预警，800 MiB 专项治理。分别审计当前跟踪文件总大小、去重后的 Git blob、Git 对象存储和 LFS；不将 GitHub size 等同于工作树大小。
- 发布 PDF、ZIP 前核验重复内容；不可无备份删除唯一原件，不擅自重写历史。
- 原项目的嵌套 GitHub Actions 工作流不会自动成为根工作流，需分别恢复和验收。
- [迁移审计记录](docs/migration-audit/)保留原始路径及提交信息，不作为旧仓库仍可访问的承诺。

## 综合仓库导航

- [高考数学资料库](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-library) · [考研数学资料库](https://github.com/jackxiang0329-source/ruoshui-postgraduate-math-library)
- [数学竞赛资源库](https://github.com/jackxiang0329-source/ruoshui-math-competition-library)

> 本轮重整不改变原始书稿或二进制内容；容量报告及链接修复以工作流实际结果为准。

## 公共排版依赖

[根 vendor/](vendor/) 是固定版本 ElegantBook 与弱水排版模板的唯一维护源。原子项目 `vendor/` 路径均使用 Git 相对符号链接兼容，不再复制模板；新项目直接引用根依赖。

- `mathematics/analysis/vendor` → `../../vendor`
- `mathematics/analytic-geometry/vendor` → `../../vendor`
- `mathematics/complex-analysis/vendor` → `../../vendor`
- `mathematics/lecture-notes/vendor` → `../../vendor`
- `mathematics/linear-algebra/vendor` → `../../vendor`
- `mathematics/probability-statistics/vendor` → `../../vendor`
- `mathematics/translations/vendor` → `../../vendor`

整理前提交：`425be8f4f054ba182c7a5b6b0b60d519e755a118`，原始模板树 SHA：`557139327cc98b973e112876c287f4d6736c8013`。Linux/macOS 正常检出；Windows 需启用支持符号链接的 Git 检出（开发者模式及 `core.symlinks=true`），否则请直接使用根 `vendor/`。单独下载子目录时需同时获取根依赖。未完成复编前不视为出版验收。

与根 ElegantBook 4.7 类文件 SHA 完全相同的 9 份项目内 `elegantbook.cls` 已改用相对 Git 符号链接，原编译路径不变；不同定制版本、版权和原始资料不变。独立分发须解引用并包含实际类文件，Windows 检出要求同上。整理前固定提交 `36d2f7328f1b58a2a7aae31ad08572f51bc2d6d6`；尚待各项目实际复编。

### 公共 TikZ 排版宏

根 [`vendor/shared-book-assets/base.tex`](vendor/shared-book-assets/base.tex) 集中维护 8 份 Git Blob 完全一致的 `base.tex`（原 SHA：`f60510011786910e3647ccbe68b8f239aba55915`）；原项目入口均为相对 Git 符号链接。题目、书稿、PDF 与历史记录不变。整理前固定提交 `7412f2107b46b492746fcf508de878e045e19576`。Windows 检出和独立打包须遵循上文符号链接要求；各项目实际复编仍待验收。

### 公共封面与标志

在 `vendor/shared-book-assets/` 集中维护完全一致的资源：`cover.jpg`（4 份）、`logo-blue.png`（5 份）和 `cover-design.tex`（6 份）。原路径保留相对 Git 符号链接，不修改其他定制封面、题目、正文及 PDF。各资源保持原 Git Blob SHA；整理前固定提交 `c2d65e798f87d66279d449aa6e2278e1123dab1c`。Windows 检出、独立打包仍遵循上文要求，实际复编待验收。

### 公共定制模板

数学分析、讲义、译著的公共模板目录中，完全一致的两组 ElegantBook 定制类文件（3 份、2 份）分别集中至 `vendor/shared-book-assets/`。原模板入口保留相对 Git 符号链接，类文件按原 SHA 区分；不修改各书项目内定制类、书稿、PDF 或版权文件。整理前固定提交 `17553842f0017560d3e1849fa304cfbf780d8612`，实际复编尚未验收。

| 原模板入口 | 唯一公共模板 |
|---|---|
| `mathematics/analysis/templates/elegantbook/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-53b8cc06.cls` |
| `mathematics/lecture-notes/templates/elegantbook/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-53b8cc06.cls` |
| `mathematics/translations/templates/elegantbook/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-53b8cc06.cls` |
| `mathematics/analysis/templates/elegantbook-legacy/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `mathematics/lecture-notes/templates/elegantbook-legacy/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |

### 译著定制类文件增量收敛

- [hernandez-laszlo-galois-theory-zh](mathematics/translations/books/hernandez-laszlo-galois-theory-zh/README.md)
- [kelley-peterson-difference-equations-zh](mathematics/translations/books/kelley-peterson-difference-equations-zh/README.md)

两书类文件与 [公共模板](vendor/shared-book-assets/elegantbook-53b8cc06.cls) 的完整 Git Blob SHA `53b8cc06cca83a24c131ea1f5b35b804d2ce3ca2` 一致，原入口改为相对符号链接，基线 `39da86c49c535df418c58682bdd54577b1890f3b`。Windows 检出和独立打包须解引用；未复编整书，未改正文、PDF、版权或数学质检状态。

### 同版译著定制类文件收敛完成

续上轮两书，以下五书的同版定制 ElegantBook 类文件全部改为相对 Git 符号链接，统一指向 [公共权威模板](vendor/shared-book-assets/elegantbook-53b8cc06.cls)（完整 Git Blob SHA `53b8cc06cca83a24c131ea1f5b35b804d2ce3ca2`），旧编译入口保留：

- [mathematical-proofs-transition-zh](mathematics/translations/books/mathematical-proofs-transition-zh/README.md)
- [mathematical-space-odyssey-zh](mathematics/translations/books/mathematical-space-odyssey-zh/README.md)
- [mathematical-tapas-zh](mathematics/translations/books/mathematical-tapas-zh/README.md)
- [raffoul-difference-equations-applications-zh](mathematics/translations/books/raffoul-difference-equations-applications-zh/README.md)
- [steinerberger-unreasonable-elegance-zh](mathematics/translations/books/steinerberger-unreasonable-elegance-zh/README.md)

整理前固定提交 `b3d95c58e320220a965c08984ff494ab578be0d9`。此次未修改正文、PDF、原始资料、版权或既有数学审校结论。Windows 检出及独立打包须解引用；实际全书复编尚未验收。该 SHA 的实体类文件在本库仅保留一份。

### 差分方程两书共用定制类

Elaydi 与 Mickens 两书的类文件逐字节一致（原 Git Blob SHA `3633814560a556495f637f70b01be07f93cb12d0`），现集中至 [公共模板](vendor/shared-book-assets/elegantbook-36338145.cls)，保留原相对路径符号链接。两书现有构建及验证脚本仍以各自 `elegantbook.cls` 为入口；Windows 检出、独立打包须解引用。基线 `bb800711e8a4b9248daeb8966bdbf308e7732b99`，未改正文、PDF、版权或数学审校结论，尚未执行全书复编。

### 旧版 ElegantBook 类文件继续收敛（2026-12-16）

四部译著的项目内类文件改用相对 Git 符号链接，按完整 Git Blob SHA 保留两个权威版本，不混用近似版本：

| 译著项目 | 权威类文件 |
|---|---|
| [garding-history-of-analysis-zh](mathematics/analysis/translations/garding-history-of-analysis-zh/README.md) | [elegantbook-802a08bc.cls](vendor/shared-book-assets/elegantbook-802a08bc.cls) |
| [analysis-limits-series-integrals-zh](mathematics/analysis/translations/analysis-limits-series-integrals-zh/README.md) | [elegantbook-a4306b38.cls](vendor/shared-book-assets/elegantbook-a4306b38.cls) |
| [unsolved-mathematical-problems-zh](mathematics/translations/books/unsolved-mathematical-problems-zh/README.md) | [elegantbook-a4306b38.cls](vendor/shared-book-assets/elegantbook-a4306b38.cls) |
| [unsolved-number-theory-geometry-zh](mathematics/translations/books/unsolved-number-theory-geometry-zh/README.md) | [elegantbook-a4306b38.cls](vendor/shared-book-assets/elegantbook-a4306b38.cls) |

原始类文件 SHA 分别为 `802a08bc1016a09b686a5f01cac37ddeefc6d20a`、`a4306b38e6bb78e46836f17f8760fa3b8693c30f`。整理前固定提交 `decde41d2b7e2e353aee6d80f59acd6f6441017d`；原项目编译入口、书稿、PDF、版权、迁移门禁及既有审校结论不变。Windows 检出与独立打包遵循上述符号链接要求；本批尚未进行整书 XeLaTeX 复编。

### 字体适配版与兼容版分类收敛（2026-12-16）

两个现行排版版本分别固定于 [ElegantBook 4.7 字体适配版](vendor/shared-book-assets/elegantbook-56c7dc44.cls)（`56c7dc4498983ffe55f59159edb147a754e84139`）和 [自包含 ctexbook 兼容版](vendor/shared-book-assets/elegantbook-bc8e21a0.cls)（`bc8e21a0096b047c03a01810d9091dd4bc7212fa`，非官方 ElegantBook）。四部书稿的原 `elegantbook.cls` 入口使用相对 Git 符号链接，不改变类文件内容或正文。原始官方类文件、回滚备用类文件、版权、图形、PDF 与历史质检均保留，不以兼容版替代官方适配版。

- [mooculus-calculus-zh](mathematics/analysis/translations/mooculus-calculus-zh/README.md) → `vendor/shared-book-assets/elegantbook-56c7dc44.cls`
- [proofs-long-form-zh](mathematics/translations/books/proofs-long-form-zh/README.md) → `vendor/shared-book-assets/elegantbook-56c7dc44.cls`
- [cornucopia-quadrilaterals-zh](mathematics/translations/books/cornucopia-quadrilaterals-zh/README.md) → `vendor/shared-book-assets/elegantbook-bc8e21a0.cls`
- [math-made-visual-cn](mathematics/translations/books/math-made-visual-cn/README.md) → `vendor/shared-book-assets/elegantbook-bc8e21a0.cls`

整理前提交 `4304ad31d5edb2391f929f1f38e5b45ce03f2a1a`。Windows 检出须启用 Git 符号链接；单独分发书稿须解引用。实际整书复编仍待验收。
