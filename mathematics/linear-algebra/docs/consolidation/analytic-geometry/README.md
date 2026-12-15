# 解析几何资料迁移

全部37个源文件在目标快照中逐项对应，其中15个公共模板直接复用，22个独有文件原字节保存。九册书保持 books/<原ID>/，原质检账本及脚本仍在 docs/、scripts/。原根 README、gitignore 与工作流保留在 original/，作为非执行性历史资料；旧相对链接按 MIGRATION.json 路径表查找。未编译，未运行旧工作流，未变更仓库可见性。完整 Git 历史仍在原库，当前快照并非历史移植；访问范围与权利核验待完成，不得提前归档或公开。

## 九册入口

2026-12-15：其中八套整目录 Git tree SHA 完全一致，当前入口集中至 `mathematics/analytic-geometry/books/`；`analytic-geometry-notes` 存在差异，暂保留两处。MIGRATION.json 为原迁移时的不可变历史映射，不代表当前路径。整理前完整快照：[固定提交](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/925879b6d8deec22ba1cce87070ad68dd25ed4a9)。

- [analytic-geometry-notes](../../../books/analytic-geometry-notes/main.tex)
- [gao-hongzhu-space-analytic-geometry-3e](../../../../analytic-geometry/books/gao-hongzhu-space-analytic-geometry-3e/main.tex)
- [gao-hongzhu-space-analytic-geometry-solutions-3e](../../../../analytic-geometry/books/gao-hongzhu-space-analytic-geometry-solutions-3e/main.tex)
- [li-yangcheng-space-analytic-geometry-2007](../../../../analytic-geometry/books/li-yangcheng-space-analytic-geometry-2007/main.tex)
- [qiu-weisheng-analytic-geometry-answers](../../../../analytic-geometry/books/qiu-weisheng-analytic-geometry-answers/main.tex)
- [ren-mingming-zhang-shijin-analytic-geometry-guide-4e](../../../../analytic-geometry/books/ren-mingming-zhang-shijin-analytic-geometry-guide-4e/main.tex)
- [shao-sen-li-bing-xiao-yongzhen-space-analytic-geometry-guide](../../../../analytic-geometry/books/shao-sen-li-bing-xiao-yongzhen-space-analytic-geometry-guide/main.tex)
- [xu-yang-yang-xingyun-space-analytic-geometry-applications](../../../../analytic-geometry/books/xu-yang-yang-xingyun-space-analytic-geometry-applications/main.tex)
- [yang-wenmao-space-analytic-geometry-exercises](../../../../analytic-geometry/books/yang-wenmao-space-analytic-geometry-exercises/main.tex)

[原仓库固定快照](https://github.com/jackxiang0329-source/ruoshui-analytic-geometry/tree/1f60e9974d89f9494da01b16a2d89d96ea490915) · [路径与哈希清单](MIGRATION.json)


2026-12-15：逐题验收总表的两个副本亦已按完整 Git blob SHA 核验一致；统一保留 [解析几何验收总表](../../../../analytic-geometry/docs/final-acceptance.tsv)。该表为既有基准记录，不等于当前两个讲义版本完全一致。原迁移映射及历史记录保持原样；整理前副本见[固定快照](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/f7c69b6dad4e30c89e03c3e76f3b1e4ab6b7fed8/mathematics/linear-algebra/docs/final-acceptance.tsv)。
