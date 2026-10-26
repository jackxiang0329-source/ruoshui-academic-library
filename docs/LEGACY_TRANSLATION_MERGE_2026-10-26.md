# 旧数学译著仓库文件级整合进度与风险台账（2026-10-26）

> 本审计适用于 `math_tran` 的工作分支 `consolidation/import-legacy-books-2026-10-26`。它不是已合并 `main` 的交付报告。源仓库 `math-book-translations` 保留原样、没有归档或删除。

## 核验口径

源头：`jackxiang0329-source/math-book-translations`，main commit `29622c68b3ad863a770ca1708da4d4cf383732af`，原 `图书翻译/` 目录 Git Tree `6ee972df674ff15d7e951b953bc96a02d22b17d5`。原目录含 **14 个书稿文件夹、714 个普通 Git 文件**。核验时逐一对照来源相对文件路径与 Git blob SHA，没有用“名称相似”判断内容一致。迁移中添加的 `main.tex`、README、质检记录及 `.migration-pending` 均为**新文件**，不计入原文件复制量。

**进展：已复制并核实 445/714 份原始文件；3 本原目录文件全部复制、3 本编辑源码部分复制、8 本尚未动，另有 269 份原文件还只在旧仓库。**

## 已完整复制原始文件的书稿（源目录内容全匹配）

| 书稿 | 目标目录 | 原文件已迁/总数 | 结果 |
|---|---|---:|---|
| 伽罗瓦理论导论【Hernandez-Laszlo】 | [`books/hernandez-laszlo-galois-theory-zh`](../books/hernandez-laszlo-galois-theory-zh/) | 78/78 | 原路径、文件模式和 Git blob SHA 对应；迁入后新增管理文件 |
| 分析的历史及若干问题 | [`books/garding-history-of-analysis-zh`](../books/garding-history-of-analysis-zh/) | 5/5 | 原路径、文件模式和 Git blob SHA 对应；迁入后新增管理文件 |
| 实分析与复分析基础【Aksoy】 | [`books/aksoy-real-complex-analysis-zh`](../books/aksoy-real-complex-analysis-zh/) | 224/224 | 原路径、文件模式和 Git blob SHA 对应；迁入后新增管理文件 |

## 编辑源文件已迁，但保留旧库附件或内部记录（不能称为全量）

| 书稿 | 已复制原文件 | 暂留旧库 | 说明 |
|---|---:|---:|---|
| [zorich](../books/zorich-analysis-solutions-zh/) | 1/4 | 3 | 源码与已复制的小型素材 SHA 一致；缺项见下文 |
| [数学分析中的问题与定理【波利亚】](../books/polya-problems-and-theorems-analysis-zh/) | 120/123 | 3 | 源码与已复制的小型素材 SHA 一致；缺项见下文 |
| [数学分析原理【Rudin】](../books/rudin-principles-analysis-zh/) | 17/23 | 6 | 源码与已复制的小型素材 SHA 一致；缺项见下文 |

### 尚未迁入的具体文件（含可复核 Git blob SHA）

**zorich**（3 个）：

- `Mathematical Analysis I (Vladimir A. Zorich) .pdf`，3,030,444 字节，Git SHA `3eaeccd64ee75e171cb97b4ea8d5afddafbac788`
- `Mathematical Analysis II (Vladimir A. Zorich) .pdf`，6,253,327 字节，Git SHA `d349c799ab493ba751c4fce94de5144571e302cf`
- `zorich_solutions.pdf`，1,204,418 字节，Git SHA `34e71465fee8c60558e84abd15fd611080cd58e8`

**数学分析中的问题与定理【波利亚】**（3 个）：

- `合订本/数学分析中的问题与定理（合订本）.pdf`，3,340,653 字节，Git SHA `05ef1c814b1bf6676db518fe53bfdd28b9796689`
- `第一册/数学分析中的问题与定理（第一卷）.pdf`，2,144,917 字节，Git SHA `7264bd751dc47f7fda7c4c7cb529002c6c7e491a`
- `第二册/数学分析中的问题与定理（第二卷）.pdf`，2,004,798 字节，Git SHA `0b6a4e762d50273ba87b17d4570fd657f84a9f2b`

**数学分析原理【Rudin】**（6 个）：

- `.codebuddy/memory/2026-08-27.md`，3,820 字节，Git SHA `e050849bab734af860c754399110b5c0a204e72c`
- `.codebuddy/memory/2026-08-28.md`，34,903 字节，Git SHA `378f28052506eebb291c77fc6ba431e966b7ba8b`
- `.codebuddy/memory/MEMORY.md`，3,409 字节，Git SHA `a0dbea7f6f504c3e95210b8da3128e385f44d94a`
- `rudin_en.pdf`，1,819,407 字节，Git SHA `69591d197ed4ff40cc16b6d1f6daef0fcae25136`
- `归档压缩包/数学分析原理【Rudin】.zip`，3,687,084 字节，Git SHA `e51903fcafabaa37be127a4daecd7ed25ac77fb2`
- `数学分析原理.pdf`，1,800,108 字节，Git SHA `cbfaae82ae26a1dc4761eebc2dfdb257bfa94498`

说明：上述缺项主要是超过当前 GitHub 连接可完整读取大小的 PDF/ZIP；Rudin 的 `.codebuddy/memory/` 是编辑器历史记录，不是必要印刷源码，故未混入目标出版目录。**九份大型 PDF/ZIP 不等于可安全删除的冗余成品**；应分别核对是否原著/译文、页数版本、版权和可复编性。

## 尚未着手的八个书稿项目

| 旧书稿目录 | 源文件数 | 状态 |
|---|---:|---|
| `哥德巴赫猜想：选论` | 19 | 源头保留，待分类及数据核验 |
| `数学分析中的极限级数和连分数积分` | 11 | 源头保留，待分类及数据核验 |
| `数学分析习题集【Piotr Biler】` | 25 | 源头保留，待分类及数据核验 |
| `数论中未解决的问题` | 29 | 源头保留，待分类及数据核验 |
| `未解决的数学问题` | 6 | 源头保留，待分类及数据核验 |
| `未解决的数论及几何问题` | 53 | 源头保留，待分类及数据核验 |
| `精进数学分析能力【Ovidiu Furdui】` | 84 | 源头保留，待分类及数据核验 |
| `贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）` | 30 | 源头保留，待分类及数据核验 |

## 目录和组卷/出版维护规则

- 新迁书稿各自在 `books/<book-id>/` 下独立保存，来源老文件一律不覆盖；图书总目录在 [`books/catalog.json`](../books/catalog.json) 和 [`CATALOG.md`](../CATALOG.md) 中登记 **16 本**（原有 10 本 + 新迁 6 本）。其中 3 本已复制全部原始文件，3 本只复制可编辑源码/可读取素材，台账明确区分。
- **所有 6 个迁入书稿均放置 `.migration-pending` 门禁**；通用 CI 的 `scripts/select_changed_books.py` 不会自动选中它们，也不会通过手动 `all` 组卷式批量构建触发它们的 PDF Release。旧项目构建策略不变。只有审查源文件、构建、版式、数学、许可、出版 QA 后，才能经专门 PR 解除标记，再以明示方式执行构建和发布。
- 原书的大 PDF、ZIP 和 `.git` 历史封装保留旧库，特别是 `_history/*.bundle` 不是普通作品 ZIP。不可在目录迁入后立即把旧仓库归档或删除。
- 现有资料尚未完成正式 XeLaTeX、索引、插图、实际 PDF 逐页视觉、术语/汉语出版校对、数学独立审稿和对外出版授权。Git 哈希一致只证明搬运忠实。

## 验收与下一步

1. 对剩余八本先做相同的来源路径/哈希清单，分别处理 TeX、图片、PDF 和历史归档；优先保留工作版源码的唯一权威位置。
2. 对 9 份大 PDF/ZIP 用能完整读取二进制的受授权环境迁入或保留明确的旧仓库引用，不应借助未核对的小片段、文件名或重建 PDF 猜测原 SHA。
3. 逐书设置 TeX 的独立工作目录/编译参数；Polya 有三个卷册入口，不要使用一个模糊的主稿覆盖另外两份；通过真实构建测试前持续保留迁移门禁。
4. 全部书稿完全核验后，再决定将旧仓库设为只读 Archived；不要删除原 Git 提交历史、压缩归档或尚无新版本的成品文件。

机器可读文件：[legacy-translation-inventory-2026-10-26.json](legacy-translation-inventory-2026-10-26.json)。
