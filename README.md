# 三千弱水 · 综合学术文库

[统一目录与命名规范](docs/library-layout-standard.md)

本仓库为合并后的正式研发入口。各项目保留独立源码、书目、质量记录和构建入口；迁入不代表数学终审或实际编译通过。

## 内容导航

- [数学译著](mathematics/translations/README.md) · [目录](mathematics/translations/)
- [数学讲义与笔记](mathematics/lecture-notes/README.md) · [目录](mathematics/lecture-notes/)
- [数学分析](mathematics/analysis/README.md) · [目录](mathematics/analysis/)
- [线性代数与高等代数](mathematics/linear-algebra/README.md) · [目录](mathematics/linear-algebra/)
- [解析几何](mathematics/analytic-geometry/README.md) · [目录](mathematics/analytic-geometry/)
- [复变函数](mathematics/complex-analysis/README.md) · [目录](mathematics/complex-analysis/)
- [概率统计](mathematics/probability-statistics/README.md) · [目录](mathematics/probability-statistics/)
- [统一物理资源库 · 物理译著](https://github.com/jackxiang0329-source/ruoshui-physics-bank/tree/main/translations)（本库旧副本暂保留待验收）
- [电工电子](engineering/electrical-electronics/README.md) · [目录](engineering/electrical-electronics/)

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
