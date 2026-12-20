# 高等数学中高难度500例

覆盖同济版高等数学上册七章，整体难度偏高，供期末复习、竞赛训练及拓展学习选用。填空、选择、判断、计算、证明各 100 道；300 道压轴、200 道较难综合。**[下载当前审校 PDF](review/gaoshu-upper-final-500-round2.pdf)**（非定稿）。[维护命令](#维护命令) · [审校记录](audit/final-review-round2.md)。

## 九个文件，各自只做一件事

| 文件 | 用途 |
| --- | --- |
| [README.md](README.md) | 唯一项目入口 |
| [problems.tex](problems.tex) | 唯一题源，填空、选择、判断、计算、证明五段；改题或解析只改这里 |
| [main.tex](main.tex) | 主文档与版式入口 |
| [topic-register.tsv](topic-register.tsv) | 考点目录；人工只改「初审依据」列，其余由题源重算 |
| [audit/final-review.tsv](audit/final-review.tsv) | 逐题数学、难度、实质去重与最终冻结台账 |
| [audit/final-review-round2.md](audit/final-review-round2.md) | 第二轮近期批次与远端证据 |
| [build_book.py](build_book.py) | 唯一构建命令，原版审校及全量回归 |
| [support.zip](support.zip) | 历史、全部回归脚本、版式组件及旧工程说明；构建前按内置清单逐件验证 |
| [review/gaoshu-upper-final-500-round2.pdf](review/gaoshu-upper-final-500-round2.pdf) | 最新实编审校稿 |

## 维护命令

请检出完整仓库以取得共享 ElegantBook 4.7 和四册通用版式文件 `vendor/500-series/series-layout.tex`。统一版式只管封面、书名页与公共配色；题目、解析、难度台账与导航结构仍由本册维护。构建需要 Python、SymPy、PyMuPDF、Node.js、Poppler、XeLaTeX 和项目中文字体（Windows 建议用 WSL）。不要修改题源的五对分隔标记。生成的拆分题源、题号索引和字符相似度筛查不再提交，均可再生。

| 要做的事 | 在项目目录执行 |
| --- | --- |
| 改题后同步派生考点列 | `python build_book.py --sync-topics` |
| 检查题量、配额及台账 | `python build_book.py --check` |
| 真实构建审校包 | `python build_book.py --review`（默认最多四路数学回归；用 `--math-jobs 1` 串行复核） |
| 核对已有审校包 | `python build_book.py --verify-evidence 目录`（不重编） |
| 导出旧式完整镜像 | `python build_book.py --unpack 新目录`（含拆分源文件、旧命令、归档与共享模板） |

本地输出只写入 `build/elegantbook/`。共享模板和许可证仍使用仓库固定版本；GitHub Actions 继续使用同一构建入口。压缩包内旧入口和历史记录可追溯，整理前版本见[固定 Git 快照](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/656478b0217a202a5900fd769cf96538fe25516a/mathematics/lecture-notes/gaoshu-upper-final-500)。字符相似度只是筛查；500 道全部独立完成数学、难度和实质去重终审，并通过编译、导航和逐页验收，才可正式发布。

