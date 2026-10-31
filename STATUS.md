# 中文书稿状态与验收

正式编译入口：main.tex。仓库保持 Private；全书使用 XeLaTeX、ElegantBook 4.7、A4 双面版式。

## 内容与文件结构

- 正文：四章 350 道习题。
- 详解：350 份同号独立解答。
- 原作者答案：272 个不同题号；原书 1.109 重复一次。
- 参考文献：29 条；原书编号图：8 张 TikZ 重绘。
- 受版本控制文件：131 个；正文片段 47 个、解答片段 50 个、附录 TeX 6 个、图形 TeX 8 个。
- main.tex 共 106 条 input 引用；最近一次结构检查未发现缺失、重复或孤立的正文输入文件。

## 已建立的编辑规范

- 中文术语表和语序规范：docs/editorial-guide.md。
- 原书 188 页来源核验：docs/eight-round-page-qa.md。
- 数学勘误及未决问题：docs/errata.md。
- 原著书目信息、版权边界及八幅编号图索引：docs/production-notes.md。
- 静态检查：scripts/check_coverage.py、scripts/check_tex_syntax.py、scripts/check_editorial.py、scripts/check_author_answers.py、scripts/check_source_figures.py。

## 验收状态

| 验收项目 | 状态 |
|---|---|
| 原书 PDF 188 页来源覆盖 | 已完成页级记录；见逐页核验台账 |
| 350 道习题与 350 份解答的编号对应 | 静态覆盖检查已建立 |
| 272 个原作者答案题号与 29 条参考文献 | 静态序列检查已建立 |
| 中文术语与读者正文措辞 | 术语表、英文残留扫描和中文技术词空格检查已扩展，读者正文已逐章修订；全书人工终校尚未完成 |
| 全部题目及作者答案的第二次数学独立证明 | 未完成；开放问题见 docs/errata.md |
| XeLaTeX 整书编译 | 未通过可核实的成功构建 |
| A4 PDF 字体、公式越界、图文位置和逐页视觉校样 | 尚未验收 |
| 正式出版及公开发行 | 须先取得翻译及出版授权 |

## 构建阻塞

最近一次可查工作流：GitHub Actions #41194733109（https://github.com/jackxiang0329-source/ruoshui-physics-trans/actions/runs/41194733109）。已将 runner 固定为 ubuntu-24.04，并加入同分支构建串行控制；该次任务仍在执行任何步骤前失败（steps: null），没有可用日志。因此尚未进入源码检查或 XeLaTeX，不能据此判断 TeX 源码有错。待 GitHub runner 可正常启动后，必须重新运行 python3 scripts/check_coverage.py、严格编辑检查和完整 XeLaTeX 构建。

## 发布原则

只有在数学核验、中文终校、XeLaTeX 编译、PDF 逐页视觉校样全部通过，并取得权利人授权后，才能将书稿标记为出版完成。
## 2026-10-31 后续排印控制修订

- 在现有 131 个受版本控制文件基础上，保留 47 个正文片段、50 个解答片段及全部题号；没有明确重复或孤立的证据时不盲删文件。
- 严格中文措辞与术语检查前移至 XeLaTeX 之前，避免耗费排印资源后才发现不合格译名。
- 电子 PDF 增强 Unicode 中文书签和打开显示规则；相关选项仍需在实际 PDF 成品中检验。
- 最近的 GitHub Actions #41195364450 仍于执行任何任务步骤之前失败（`steps: []`），因此尚无最新成功编译与逐页印前验证。
