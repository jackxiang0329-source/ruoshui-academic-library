# 旧数学译著仓库整合审计与迁移台账（2026-10-26）

> 状态：工作分支 `consolidation/import-legacy-books-2026-10-26`，未合并到 `main`；源仓库 `math-book-translations` 未删除、未归档或修改。Git SHA 一致证明复制忠实，不等于数学和出版质量通过。

## 全库进度

- 源 `图书翻译/` 包含 **14 个项目、714 份原始 Git 文件**。
- **472 份原始文件已复制并核对 Git blob SHA，242 份仍只在旧仓库**。
- **3 本**全量复制了来源目录，**5 本**仅部分复制（主要缺大 PDF/ZIP），**6 本**尚未开始。
- 目标目录共登记 18 个工程（原有 10 个、迁入 8 个）；八本均受 `.migration-pending` 阻断，未经审核不得自动发布。

## 逐书进度

| 源项目 | 新目录 | 原始文件已复制 | 完整性 |
|---|---|---:|---|
| zorich | [`books/zorich-analysis-solutions-zh`](../books/zorich-analysis-solutions-zh/) | 1/4 | 部分复制，旧库保留缺项 |
| 伽罗瓦理论导论【Hernandez-Laszlo】 | [`books/hernandez-laszlo-galois-theory-zh`](../books/hernandez-laszlo-galois-theory-zh/) | 78/78 | 原始文件完整 |
| 分析的历史及若干问题 | [`books/garding-history-of-analysis-zh`](../books/garding-history-of-analysis-zh/) | 5/5 | 原始文件完整 |
| 哥德巴赫猜想：选论 | [`books/goldbach-conjecture-essays-zh`](../books/goldbach-conjecture-essays-zh/) | 18/19 | 部分复制，旧库保留缺项 |
| 实分析与复分析基础【Aksoy】 | [`books/aksoy-real-complex-analysis-zh`](../books/aksoy-real-complex-analysis-zh/) | 224/224 | 原始文件完整 |
| 数学分析中的问题与定理【波利亚】 | [`books/polya-problems-and-theorems-analysis-zh`](../books/polya-problems-and-theorems-analysis-zh/) | 120/123 | 部分复制，旧库保留缺项 |
| 数学分析原理【Rudin】 | [`books/rudin-principles-analysis-zh`](../books/rudin-principles-analysis-zh/) | 17/23 | 部分复制，旧库保留缺项 |

| 数学分析中的极限级数和连分数积分 | [`books/analysis-limits-series-integrals-zh`](../books/analysis-limits-series-integrals-zh/) | 9/11 | 部分复制，旧库保留缺项 |

## 仍未迁入的书稿

| 旧目录 | 原文件数 |
|---|---:|
| `数学分析习题集【Piotr Biler】` | 25 |
| `数论中未解决的问题` | 29 |
| `未解决的数学问题` | 6 |
| `未解决的数论及几何问题` | 53 |
| `精进数学分析能力【Ovidiu Furdui】` | 84 |
| `贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）` | 30 |

## 部分迁入项目的缺件清单

### zorich

- `Mathematical Analysis I (Vladimir A. Zorich) .pdf`（3030444 字节；Git SHA `3eaeccd64ee75e171cb97b4ea8d5afddafbac788`）
- `Mathematical Analysis II (Vladimir A. Zorich) .pdf`（6253327 字节；Git SHA `d349c799ab493ba751c4fce94de5144571e302cf`）
- `zorich_solutions.pdf`（1204418 字节；Git SHA `34e71465fee8c60558e84abd15fd611080cd58e8`）

### 哥德巴赫猜想：选论

- `哥德巴赫猜想：选论.pdf`（1247752 字节；Git SHA `a7b42011159f297b721e5c95e409aa6dad86bd31`）

### 数学分析中的问题与定理【波利亚】

- `合订本/数学分析中的问题与定理（合订本）.pdf`（3340653 字节；Git SHA `05ef1c814b1bf6676db518fe53bfdd28b9796689`）
- `第一册/数学分析中的问题与定理（第一卷）.pdf`（2144917 字节；Git SHA `7264bd751dc47f7fda7c4c7cb529002c6c7e491a`）
- `第二册/数学分析中的问题与定理（第二卷）.pdf`（2004798 字节；Git SHA `0b6a4e762d50273ba87b17d4570fd657f84a9f2b`）

### 数学分析原理【Rudin】

- `.codebuddy/memory/2026-08-27.md`（3820 字节；Git SHA `e050849bab734af860c754399110b5c0a204e72c`）
- `.codebuddy/memory/2026-08-28.md`（34903 字节；Git SHA `378f28052506eebb291c77fc6ba431e966b7ba8b`）
- `.codebuddy/memory/MEMORY.md`（3409 字节；Git SHA `a0dbea7f6f504c3e95210b8da3128e385f44d94a`）
- `rudin_en.pdf`（1819407 字节；Git SHA `69591d197ed4ff40cc16b6d1f6daef0fcae25136`）
- `归档压缩包/数学分析原理【Rudin】.zip`（3687084 字节；Git SHA `e51903fcafabaa37be127a4daecd7ed25ac77fb2`）
- `数学分析原理.pdf`（1800108 字节；Git SHA `cbfaae82ae26a1dc4761eebc2dfdb257bfa94498`）


### 数学分析中的极限级数和连分数积分

- `数学分析中的极限级数和连分数积分.pdf`（1347637 字节；Git SHA `02b491e77e8f08035f7457022b1d30db0a53b9e4`）
- `数学分析里面的极限级数和连分数积分（英文版）.pdf`（1690904 字节；Git SHA `bb8da211129d924fbccfd94c48327ad1fb35832c`）

## 合并与发布门禁

1. 新迁入书稿的原始 TeX、图片、模板与相对路径不因合并而被覆盖；新增 `main.tex` 只作为工作入口适配，尚未取得完整编译验证。
2. 当前 GitHub 接口对部分大于 1MB 的 PDF、ZIP、TeX 返回空内容；这些原件**仍留旧库**。尤其原著 PDF 的版权授权、是否适合搬运到源码仓库必须单独核验。
3. `scripts/select_changed_books.py` 排除带 `.migration-pending` 的项目，避免未经核验的译稿自动进入 PDF Releases。解除门禁必须有明确的人工 QA、构建与权利审查。
4. `_history/*.bundle` 等历史 Git 归档尚未迁移；原提交历史没有并入目标库，不能删除或直接 Archive 原库。
5. 真实性核验：目标 Git SHA 与原 Git SHA 对应；数学终审、全文出版语言校对、实际 XeLaTeX 和 PDF 逐页视觉**均未因此完成**。

完整机器可读来源、哈希和缺项： [legacy-translation-inventory-2026-10-26.json](legacy-translation-inventory-2026-10-26.json)。
