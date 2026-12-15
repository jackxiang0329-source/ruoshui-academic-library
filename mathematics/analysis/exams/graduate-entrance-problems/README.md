# 考研数学分析与高等代数：学科完全分开、按知识专题编译

全库3,003个来源一级题号，数学分析 **2,380**，高等代数 **623**。另外24道原创拓展题不计入来源数量。

## 两份独立主稿

| 学科 | 编译主稿 | 专题章节 | make目标 |
|---|---|---|---|
| 数学分析 | [analysis.tex](analysis.tex) | [4份正文合订文件（20章）](chapters/analysis/) | graduate-entrance-analysis |
| 高等代数 | [algebra.tex](algebra.tex) | [2份正文合订文件（10章）](chapters/algebra/) | graduate-entrance-algebra |

在仓库根目录运行 make graduate-entrance-problems 可分别编译两本，不会产生数分高代混合合订本。

数学分析的专题依次为：数列极限、函数极限、连续性、导数与微分、中值定理、实数完备性、不定与定积分、反常积分、数项级数、函数列与一致收敛、幂级数、Fourier级数、多元极限、多元微分、隐函数、含参积分、重积分、曲线积分、曲面积分、综合模拟与复试题。

高等代数的专题依次为：多项式、行列式、线性方程组、矩阵运算、二次型、线性空间、线性变换、特征值与Jordan标准形、欧氏空间与双线性型、综合代数题。

## 题量、来源与回溯

| 来源 | 一级题号 |
|---|---:|
| 《考点解析》数学分析 | 1,417 |
| 博士家园中科院专卷 | 149 |
| 博士家园各院校专卷 | 895 |
| 刘博雷、伊平数学分析 | 246 |
| 刘博雷、伊平高等代数 | 296 |
| **全部来源题号** | **3,003** |

[3,003行来源映射](source-map.tsv)记录每道题原ID、所属学科、新知识章节、历史源文件。活跃编译目录仅保留两份独立主稿、一份共享排版配置和按学科分开的章节；旧的318份碎片源稿与混合版PDF均不再参与当前编译。`source-map.tsv` 的 `original_file` 列专指历史文件名，非当前编译路径。原有318份正式题源文件可在[重构前完整备份](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/backup/pre-topic-3003-refactor-2026-11-22/exams/graduate-entrance-problems)原样恢复。

24道原创题单独保存在 [分析原创训练](chapters/analysis/21-original.tex) 和 [代数原创训练](chapters/algebra/11-original.tex)。大连理工2001年另9条未核候选题只在 [pending](pending/) 目录中保留，不纳入3003正式题号。

[来源缺口](SOURCE_GAPS.md) · [勘误](ERRATA.md) · [项目进度](PROGRESS.md) · [博士家园938页来源台账](../../docs/BOSHI_15_PASS_SOURCE_LEDGER.md) · [逐页审计](../../docs/BOSHI_PAGE_AUDITS.md)。

## 质量检查与编译

- [全库结构质量检查](../../scripts/check_graduate_entrance_project.py)：两主稿、30个专题、3003个唯一来源编号、来源映射、24道原创、938页来源对应。
- [博士家园批次检查](../../scripts/check_boshi_15pass_all.py)：15批物理页覆盖、典型院校来源与学科归属。
- [GitHub Actions工作流](../../.github/workflows/graduate-entrance-problems.yml)：单独编译分析与代数，并在成功后发布独立PDF。

注意：已整理的来源编号不表示全部解析经过独立数学同行审核。浙江2007数分来源为第三方个人整理，浙江2008高代原卷不完整，USTC2015矩阵数值遗漏，武汉2015数学分析有原印错误，PDF338–339有损坏。源码提交也不等于PDF已经成功编译。

## 2026-11-30 正文无损合订

30个逻辑专题按原有顺序每5章合成一份直接编译的正文：分析4份、代数2份；新增正式正文6份、删除旧散章30份，净减24。原章节内容2,147,843字节、30/30 Git blob SHA回读一致；3,003个来源ID逐题与现有来源台账的学科、章号完全匹配（分析2380、代数623）。两学科主稿、24道原创、9条未核候选题及来源台账不改。旧章节名为逻辑定位与历史源标识，原始内容可由 `scripts/check_graduate_entrance_project.py` 的 `chapter_sources(subject)` 提取。新Python门禁、XeLaTeX及PDF尚未实际验收。
