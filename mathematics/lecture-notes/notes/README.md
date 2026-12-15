# 专题笔记与资料

| 专题 | 内容 |
| --- | --- |
| [中学数学整理](中学数学整理/) | 中学数学总结、试题与术语表 |
| [数列上下极限](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/sequence-limsup-liminf) | 讲义、XeLaTeX 源码与正式 PDF（数学分析仓库） |
| [数学四大顶刊20年分析](数学四大顶刊20年分析/) | 分析报告、数据脚本与 PDF |
| [未解决的数学分析和数论问题](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/open-analysis-and-number-theory) | 译稿、附录与质检规范 |
| [菲尔兹奖获得者](菲尔兹奖获得者/) | 人物资料、排版稿与 PDF |
| [彩礼婚姻稳定性模型](彩礼婚姻稳定性模型/) | 建模案例、源码与 PDF |
| [三个最美的数学公式](三个最美的数学公式/) | 科普讲义源码与 PDF |
| [MSE 高赞答案](MSE高赞答案/) | 论坛选编、原始数据与 PDF |
| [元素周期表](元素周期表/) | 周期表原稿、增强稿与 PDF |
| [工作记录](工作记录.md) | 翻译和资料整理的历史工作记录 |

四大顶刊分析、未解决问题、菲尔兹奖资料和三个最美的数学公式共用[旧版 ElegantBook 模板](../templates/elegantbook-legacy/)。
编译时进入相应专题目录，在 XeLaTeX 环境下执行 `latexmk -xelatex 主文件.tex`。
四大顶刊分析的主稿还需要由随附分析脚本生成 `data/*.tex`，仓库内的报告 PDF 可以直接阅读。

## 目录迁移对照

| 整理前 | 当前目录 |
| --- | --- |
| `专题资料/中学数学整理/` | [中学数学整理](中学数学整理/) |
| `专题资料/数学分析/数列上下极限/` | [数列上下极限](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/sequence-limsup-liminf) |
| `总结分析/数学四大顶刊20年分析/` | [数学四大顶刊20年分析](数学四大顶刊20年分析/) |
| `总结分析/未解决的数学分析和数论问题/` | [未解决的数学分析和数论问题](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/open-analysis-and-number-theory) |
| `数学史与人物/菲尔兹奖获得者/` | [菲尔兹奖获得者](菲尔兹奖获得者/) |
| `数学建模/彩礼婚姻稳定性模型/` | [彩礼婚姻稳定性模型](彩礼婚姻稳定性模型/) |
| `数学科普/3个最美数学公式/` | [三个最美的数学公式](三个最美的数学公式/) |
| `网络数学/MSE论坛点赞量前200/` | [MSE高赞答案](MSE高赞答案/) |
| `跨学科资料/元素周期表/` | [元素周期表](元素周期表/) |
| `数学建模/memory/` | [工作记录.md](工作记录.md) |

<details>
<summary>2026-10-24 历史迁移记录</summary>

### 2026-10-24 文件分类调整

使用原 Git tree 对象无损迁移，保留源目录 SHA，19 个文件不重新编码。

| 原位置 | 新位置 | 文件数 | 原 tree SHA |
|---|---|---:|---|
| `总结分析/HighSchoolMath` | `专题资料/中学数学整理` | 6 | `c0ab6ccf1dfe59943524ee276bfeafacd56eba2a` |
| `总结分析/MSE论坛点赞量前200` | `网络数学/MSE论坛点赞量前200` | 3 | `ba2bb4f7afcb64653d4923d81459ede17e49a8c0` |
| `随笔拓展/元素周期表` | `跨学科资料/元素周期表` | 3 | `a509e39a0e4b0e711180c4e26a07755f543179a9` |
| `总结分析/3个最美数学公式` | `数学科普/3个最美数学公式` | 2 | `a512c433ebe307db0b3e39167bae6b1184315ced` |
| `总结分析/菲尔兹奖获得者` | `数学史与人物/菲尔兹奖获得者` | 5 | `28ad80e75591853b80e6b2c11f04d6ea5e963fcc` |

已移出 Git 当前树的 4 个编译或 Python 缓存：`_charts.cpython-314.pyc`、`彩礼婚姻稳定性模型.aux`、`彩礼婚姻稳定性模型.log`、`彩礼婚姻稳定性模型.toc`，历史仍保留。

备份分支：`backup/pre-classification-2026-10-24`。本地旧来源目录须同步调整，否则旧路径会重新出现。

</details>
