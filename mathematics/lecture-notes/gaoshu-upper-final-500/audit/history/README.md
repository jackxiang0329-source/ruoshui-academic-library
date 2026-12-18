# 历史记录与回归

[现行项目首页](../../README.md) · [正式终审规范](../README.md)

- [早期项目日志](README-legacy.md)、[已退役的精修规范](REFINEMENT.md) 仅供追溯，不能用来判断现在的题量、难度或编译状态。
- [replay/](replay/) 存放旧修订表和一次性改题脚本。文件按原样归档，独立于当前合稿与发布链路；需要重放时使用当时的 Git 提交及目录布局，不对当前源码运行。早期模板安装脚本仅以 [文本快照](replay/install_elegantbook.py.txt) 保留；正式构建改用仓库共享模板和许可证，避免向符号链接写入。
- [checks/](checks/) 存放旧版回归脚本。它们仍由 [verify_all_math.py](../../verify_all_math.py) 纳入常规验证，验证旧题历史中间式，不代替当前题目的解析与新专项检查。
- [rounds/](rounds/) 存放早期逐轮审校报告；[refinement/](refinement/) 存放逐题明细和专题复核记录；[similarity/](similarity/) 存放历史筛查代表表。
- 现行入口见 [审校首页](../README.md)，历史相似度的 Git SHA 见 [历史筛查索引](topic-similarity-history.md)。

## 批次索引

- [第一轮审校全记录](final-review-round1.md) 独立归档，第二轮较早批次查阅 [第 1–20 批](final-review-round2-01-20.md) 、[第 21–40 批](final-review-round2-21-40.md) 和 [第 41–56 批](final-review-round2-41-56.md)。
- [第二轮第 57–64 批](final-review-round2-57-64.md) · [第 65 批至今](../final-review-round2.md)。
