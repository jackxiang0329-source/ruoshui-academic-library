# 三千弱水 · 数学译著与 LaTeX 排版

> 数学著作中文翻译、数学内容审校、插图复绘与 ElegantBook / XeLaTeX 排版的长期维护仓库。

本目录为综合学术文库的数学译著分区，主要保存可追溯的译稿源码、图形、术语和质量记录。**译稿完成、源码检查通过、PDF 编译成功、出版级终审通过是不同状态**，不能相互替代。

**快速导航**

[📚 中英双语书目](CATALOG.md) · [图书项目目录](books/README.md) · [差分方程双书编译状态](docs/difference-equations-compile-status.md) · [统一质量标准](docs/math-book-quality-standard.md) · [协作规则](AGENTS.md) · [翻译流程](docs/translation-workflow.md) · [Actions](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions) · [历史 Releases](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases)

## 一、主要翻译项目

完整的中英文书名、原著作者、学科分类、译稿阶段、质检记录和链接统一在 **[CATALOG.md](CATALOG.md)** 查询；下表作为首页的快捷入口，不复制容易过期的逐轮统计。

### 差分方程专题

| 图书 | 源码与记录 | 当前需要关注的事项 |
| --- | --- | --- |
| **《差分方程导论》**（Saber Elaydi，第三版） | [项目](books/elaydi-difference-equations-zh/) · [进度](books/elaydi-difference-equations-zh/progress.md) · [质检](books/elaydi-difference-equations-zh/quality-check.md) | 10 章源码已按章合并；合并后仍需重新完整编译及数学、视觉终审 |
| **《差分方程：理论、应用与进阶专题》**（Ronald E. Mickens，第三版） | [项目](books/mickens-difference-equations-zh/) · [进度](books/mickens-difference-equations-zh/progress.md) · [质检](books/mickens-difference-equations-zh/quality-check.md) | 9 章源码已按章合并；合并后仍需重新完整编译及数学、视觉终审 |

两书使用独立的 `main.tex` 与 ElegantBook 类文件。历史上分别实编出的 **270 页 / 325 页** A4 PDF 属于**按章合并前**的源码版本，不能作为当前主分支的编译验收结论；成品是否已上传、工作流是否成功及后续处理，以 [编译与交付状态](docs/difference-equations-compile-status.md) 和 [Actions](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions) 为准。

### 数学可视化、几何与数学小品

- [《数学可视化：用图像理解数学》](books/math-made-visual-cn/)
- [《数学图标：二十个关键图像的探索》](books/icons-of-mathematics-zh/)
- [《数学太空漫游：21世纪的立体几何》](books/mathematical-space-odyssey-zh/)
- [《四边形的宝库》](books/cornucopia-quadrilaterals-zh/)
- [《数学小品（第一卷、第二卷合订本）》](books/mathematical-tapas-zh/)

### 数学证明、代数与概率

- [《数学证明：向高等数学过渡》](books/mathematical-proofs-transition-zh/)
- [《证明：一本长篇数学教科书》](books/proofs-long-form-zh/)
- [《应用代数：密码学、秘密共享、纠错等》](books/slinko-algebra-for-applications-zh/)
- [《一学期概率论教程》](books/misiewicz-probability-zh/)

### 历史迁入、待进一步验收的项目

- [《伽罗瓦理论导论》](books/hernandez-laszlo-galois-theory-zh/)
- [《哥德巴赫猜想：选论》](books/goldbach-conjecture-essays-zh/)
- [《数论中未解决的问题》](books/unsolved-number-theory-problems-zh/)
- [《未解决的数学问题选编》](books/unsolved-mathematical-problems-zh/)
- [《未解决的数论及几何问题》](books/unsolved-number-theory-geometry-zh/)
- [《大学生数学奥林匹克竞赛题集》](books/berkovich-math-olympiad-zh/)

**项目归属说明：** 数学分析方向的已迁移译著统一在 [ruoshui-math-analysis / translations](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations) 维护；本仓库保留相关跳转入口，不应把迁移占位目录当作仍在这里维护的完整译稿。历史迁入、缺件和核验状态详见 [迁移记录](docs/legacy-books-branch-status.md)。

## 二、仓库结构

```text
.
├── README.md                    # 首页与快速导航
├── CATALOG.md                   # 自动生成的中英双语书目
├── AGENTS.md                    # 长期协作与交接规则
├── books/
│   ├── catalog.json             # 书目数据源
│   └── <book-id>/
│       ├── README.md            # 单书说明
│       ├── main.tex             # 正式编译入口
│       ├── chapters/            # 章节译稿（按书实际情况组织）
│       ├── figures/             # 必要图片、图形资源
│       ├── progress.md          # 翻译范围与下一断点
│       └── quality-check.md     # 数学、语言、插图、编译质检
├── templates/elegantbook/       # 新建图书模板
├── docs/                        # 规范、编译及迁移记录
├── scripts/                     # 书目、构建、检查工具
└── .github/workflows/           # 自动验证及构建
```

上图是**推荐结构示意**，不是对每一本书现存文件的逐项承诺。不同图书可能有独立术语表、封面、附录或专用 QA 工具；迁移导航目录不一定包含 `main.tex`。

**源码精简原则：** 每书保留唯一正式入口，正文优先按章合订；保留必要插图和数学测试。合并前后须检查 `\input`、标签、交叉引用、图形路径和质检脚本，旧章节通过 Git 历史追溯，不能为了减少文件数而牺牲可复编性。

## 三、如何继续翻译与质检

1. 先读 [AGENTS.md](AGENTS.md) 和 [翻译流程](docs/translation-workflow.md)，然后查看目标书的 `README.md`、`progress.md`、`quality-check.md`。
2. 以远端实际分支与 commit 为基线，核实原著页码、章节/题号、既有 PR 与真正已验收的范围。
3. 增量修改章节、插图、术语及相应记录；同步维护书目状态，避免重复翻译或覆盖已审定内容。
4. 检查工作流及真实产物，记录仍未解决的问题和下轮断点。**PR 未合并不算进入主分支；Actions 未通过不算成功编译。**

新书可从仓库根目录初始化（需 Python 3）：

```bash
python3 scripts/create_book_from_elegant.py my-new-book '中文书名'
```

新书须登记在 [books/catalog.json](books/catalog.json)，更新并检查双语目录：

```bash
python3 scripts/update_book_catalog.py
python3 scripts/update_book_catalog.py --check
```

## 四、LaTeX 编译与 PDF

- **排版基准：** 官方 ElegantBook 4.7、A4、XeLaTeX；使用可追溯的 TeX/TikZ 图形与规范的中文术语。部分历史项目仍有兼容类文件，应逐书验证，不可直接批量替换。
- **普通图书：** 参考原子项目工作流 [Build changed math books](.github/workflows/build-pdf.yml)；主要针对修改过的 TeX/图形进行构建。纯进度 Markdown 变更通常不重编 PDF。
- **差分方程双书：** 参考原子项目 [专用工作流](.github/workflows/build-difference-books.yml)，或在具备 TeX Live、XeLaTeX、latexmk、中文字体和相关宏包的环境中执行：

```bash
python3 scripts/verify_difference_books.py
python3 scripts/test_difference_math_batch32.py -v
python3 scripts/build_difference_books.py
```

仅编译一本时可追加 `--book elaydi-difference-equations-zh` 或 `--book mickens-difference-equations-zh`。只有在实际构建、检查通过并确认工作树条件符合要求后，才按专用脚本说明考虑 `--push`；它会写入 PDF 文件，不应当作无副作用的测试选项。

**下载与验收：** 子目录中的历史工作流不会自动执行，须在根工作流启用并实际验收。进入 [Actions](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions) 查看当前运行结果、构建日志和临时 Artifacts；进入 [历史 Releases](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases) 查看已有版本。历史私有仓库文件需要相应访问权限。历史 Release 的存在**不证明最新源码已编译或出版终审通过**。

## 五、质量标准与维护边界

以 [数学图书翻译与出版统一执行规范](docs/math-book-quality-standard.md) 为准，分别留痕：

1. **Q1 原著覆盖：** 正文、公式、图表、习题、答案、附录、参考文献与索引。
2. **Q2 数学正确性：** 命题条件、公式、定理、证明和必要的独立验算。
3. **Q3 图表准确性：** 图形语义、比例、标号、对应原页与 TikZ 复绘。
4. **Q4 中文与术语：** 译文忠实、表达自然、专名及记号统一。
5. **Q5 PDF 视觉：** 真实编译后检查中文字体、公式溢出、版面与页码。
6. **Q6 回归与复编：** 依赖齐全、交叉引用稳定、干净环境可重复构建。

每项应标注**检查范围、结果、证据和遗留问题**；自动化测试不能替代全书逐页的数学及视觉终审。

- 原版受版权限制的书籍和扫描 PDF 使用授权且受控的存储；不要随意提交、公开或分发。
- Git 主要保存可维护的源码、必要的图片资源与检查记录；构建产物按各书实际工作流管理。已纳入源码依赖的历史 PDF 图形不得当作临时缓存删除。
- 不提交 API 密钥、令牌和隐私文件；不擅自更改仓库可见性。
- 过往迁入与源码精简可通过 [历史恢复及缺件记录](docs/legacy-books-branch-status.md)、[迁移快照](docs/legacy-source-snapshot/README.md) 和 Git 提交历史追溯；旧阶段的 TeX 数量和成功状态不作为当前进度。

---

[编辑器历史归档](docs/editor_history.md)

**维护原则：以源码为准、以核验为据、以真实构建为交付依据。**
