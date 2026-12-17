# 第十一轮：完整源码实编译及选择题分页修复

## 来源及实际测试

用户上传了 GitHub 独立导出快照 191c4ae55fe028e1906d2657e84881f4f78d99f9 的 ZIP，完整项目目录对应 Git tree 5857068dfca09b9604efe01c38fd549c6854514b。ZIP 完整性检查通过，解压得到完整项目和工作流；不再依赖网络克隆。

- 实际执行原 Python assemble.py --check：500 道题、500 条解析、章节配额、客观题答案分布、难度和三份派生正文一致性通过。
- 实际运行三套数学验证：94/94、155/155、22/22，合计 271 项通过。非 271 道独立题目的形式化验证。
- 首次完整 build_book.py --compat：双次 XeLaTeX 成功，114 页；七类日志检查全部为零。verify_pdf.py 实际全书通过 1000 个锚点和 1500 条导航路径。
- 全部 114 页缩略图浏览发现部分选择题题干或选项跨页；修订 assemble.py 的选择题派生规则，使每题以 minipage 保持完整。再运行 assemble.py 生成正文并由 build_book.py --compat 独立检查。
- 修订版双次编译成功，112 页，七类日志检查均为零；verify_pdf.py 再次全量通过。另从实际 PDF 按题号逐题检查选择题的同页 A/B/C/D 四个选项，100/100 通过。修订版全部页面已渲染，抽查了修订后选择题排版；尚未逐页按原尺寸完整核查。

## 构建指纹

- 修订 assemble.py Git blob：4c01c11af8262f67af6031a7e6c9bd27dc2d9838
- 修订 generated/questions.tex Git blob：811d94b456de776684a46561b2c36c5e6fb0c9ec
- 112 页 PDF SHA-256：aacf76d36f62f343138844d86eb45ddfcfaa3c38f6c84ed8ed5535e37678f482

本轮不改动数学题干或答案。正式主文档仍需 ElegantBook；本环境仅安装 ctexbook，故所得 PDF 是完整兼容版，并非正式 ElegantBook 定稿。尚未完成高分辨率逐页视觉终审、剩余语义去重和正式版本发布。
