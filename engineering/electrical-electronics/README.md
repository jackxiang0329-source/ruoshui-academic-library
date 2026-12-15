# 电工电子教材与讲义

参照复变函数仓库分类管理，资料仅供合法授权范围内学习与审校，保留原书版权信息。

| 分类 | 当前数量 |
|---|---:|
| 01 基础教材 | 9 |
| 02 进阶教材与专题 | 0 |
| 03 工程应用 | 0 |
| 04 习题解析与复习 | 6 |
| 05 英文教材与讲义 | 0 |

## 书目索引

- [《电工学（第8版）上册 电工技术》](01-basic-textbooks/07-qin-electrical-engineering-8-upper/)：章节导航。
- [《电工学（第8版）下册 电子技术》](01-basic-textbooks/08-qin-electrical-engineering-8-lower/)：章节导航。
- [《电工学（上册）电工技术辅导及习题精解（秦曾煌第7版）》](04-exercises-review/05-qin-electrical-engineering-7-upper-solutions/)：章节导航。
- [《电工学（下册）电子技术辅导及习题精解（秦曾煌第7版）》](04-exercises-review/06-qin-electrical-engineering-7-lower-solutions/)：章节导航。
- [《电工学简明教程（第3版）》](01-basic-textbooks/09-qin-electrical-engineering-concise-3/)：章节导航。
- [电工学五本合订原始MD及校验](source-original/electrical-books-01/)：11份附件，标称1–2062页，11/11远端字节一致；专业复审待开展。

- [《电路分析与电子技术基础（I）——电路原理》](01-basic-textbooks/05-zju-circuit-principles/)：浙江大学九章及附录导航。
- [《电路原理》于歆杰、朱桂萍、陆文娟](01-basic-textbooks/06-tsinghua-circuit-principles/)：清华版六章及附录导航，OCR错号待核。
- [《邱关源电路课后习题重点必刷手册》](04-exercises-review/04-qiu-circuit-priority-exercises/)：与第5版教材关联，星级及题面待核，不重复计题。
- [电子电路三本合订03原始MD及校验](source-original/circuit-books-03/)：6份原件，合订页段1–1042，6/6 SHA一致；专业复审待开展。

- [《电路（第十版）》Nilsson–Riedel中文译本](01-basic-textbooks/03-nilsson-riedel-electric-circuits-10/)：18章及附录导航。
- [《电路（第5版）》邱关源、罗先觉](01-basic-textbooks/04-qiu-luo-circuit-5/)：18章及附录导航。
- [《电路分析基础答疑解惑与典型题解》](04-exercises-review/03-bupt-circuit-analysis-qa/)：课程概要及2010–2018年期中、期末试题答案导航，2019年标题后正文待核。
- [电子电路三本合订02原始MD及校验](source-original/circuit-books-02/)：8份原件，合订页段1–1416，8/8 SHA一致；专业复审待开展。

- [《电路分析基础（中英文版）》](01-basic-textbooks/01-circuit-analysis-bilingual/)：双语原文及章节点。
- [《模拟电路与数字电路（第4版）》](01-basic-textbooks/02-analog-digital-circuits/)：原文及章节点，末尾答案待核。
- [《电路考研精要与典型题解析》](04-exercises-review/02-circuit-entrance-exam/)：原文、典型题、阶段测试及真题导航。
- [电子电路三本合订01原始MD及校验](source-original/circuit-books-01/)：5份原始文件，合订页段1–1000；跨书原件只存一次，复审与正式编译待开展。

- [《2024年国家电网招聘考试必刷2000题》](04-exercises-review/01-state-grid-2024/)：7个专业模块、2063道题及解析，独立 XeLaTeX 编译入口。

详见 [审校进度](PROGRESS.md)。新增资料按实际收录情况创建目录，不建立空目录占位。每书原则上最多六个 TeX 文件；原图独立存放。

## 编译

对于已有TeX编译入口的书籍，在书籍目录运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。需 TeX Live 和 Noto CJK 字体。原 GitHub Actions 配置见[迁移审计](../../docs/migration-audit/workflows/engineering/electrical-electronics/latex.yml)；该历史配置当前不是执行入口，恢复后须实际验收。
