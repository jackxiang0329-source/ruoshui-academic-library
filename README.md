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

[根 vendor/](vendor/) 是公共排版模板及资源的维护入口；原项目路径按需保留相对 Git 符号链接。不同定制版本、原始题源、版权与历史记录保持独立。

[共享资源路径、版本 SHA、迁移记录及验收要求](docs/library-layout-standard.md#公共排版依赖)统一维护在现有目录规范中。Windows 检出须支持 Git 符号链接，独立分发须解引用；静态去重不等于整书复编通过。

<a name="公共-tikz-排版宏"></a>
<a name="公共封面与标志"></a>
<a name="公共定制模板"></a>
<a name="译著定制类文件增量收敛"></a>
<a name="同版译著定制类文件收敛完成"></a>
<a name="差分方程两书共用定制类"></a>
<a name="旧版-elegantbook-类文件继续收敛2026-12-16"></a>
<a name="字体适配版与兼容版分类收敛2026-12-16"></a>
