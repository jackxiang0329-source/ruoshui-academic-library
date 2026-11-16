# 北京大学 × 清华大学 高等数学与微积分习题与解答

**可编译 LaTeX 子工程；保留完整题面和独立解答；按知识章节编排。** 这是个人整理项目，不是学校官方出版物。

## 内容与核验层级（2026-10-28）

- **正式排版的可编辑题解：113 道**（以已录入的 101 道旧稿为基础，新增北大 2017 秋作业 1 的独立题目 1 道，清华 2024—2025 学年微积分 A1 期末 11 道）。每道对应 `meta/items.json` 的一个稳定编号。
- 北大旧稿 80 道使用 2021 秋课程作业编号，**题意重述、解答独立编写**，尚未逐题专家审校。2017 秋首批题与 2021 秋部分重合，不重复计数。
- 清华旧稿是两份高等微积分 **期中** 的部分小问；本轮另新增 **期末** 题，来自民间公开网页的数学题面，已与 `THU-math-source` 对应年份文件的存在性核实，但尚未逐页比对扫描件。
- **来源≠题目已经录入**：在 `meta/discovered_sources.json` 和本 README 中登记的 PDF、网站、作业说明只是候选来源；未进入 `book/main.tex` 的原题不算完成。
- **授权≠公开可访问**：官方、第三方资料权利需逐份判断，自动收录流程只更新 URL、SHA、分类，**不自动提交第三方 PDF 或原始答案**。

## 章节

实数与函数；数列极限；函数极限与连续；导数与可微；微分中值定理；泰勒公式；函数性态；积分与判别；几何应用；级数；多元分析；微分方程；综合题。

## 编译

```sh
python3 scripts/build_book.py
cd book
xelatex -interaction=nonstopmode -halt-on-error -no-shell-escape -output-directory=../output main.tex
xelatex -interaction=nonstopmode -halt-on-error -no-shell-escape -output-directory=../output main.tex
cd ..
python3 scripts/qa_book.py
```

- 优先加载 `elegantbook.cls`；缺少该类时自动使用 CTeX 兼容样式，仍为 XeLaTeX 可编辑源码。
- 需要 `texlive-xetex`、中文 LaTeX、`tcolorbox`、`pgfplots`、`Noto Serif CJK SC`、`poppler-utils`。
- 主书 **只包含精美封面、章节标题、习题及解答**，未加入进度页/爬虫记录/版权免责页。
- 自动扫描：`python3 scripts/discover_sources.py`，只索引官方北大历年作业和 THU 公共仓库；断网失败不覆盖已有数据。`--offline-validate` 验证已有快照。

## 原始来源（链接为来源，不代表全文授权）

- 北大《数学分析 I》2017 秋（14 份）：https://math.pku.edu.cn/teachers/wangjj/2017fall/index.html
- 北大《高等数学 A》2021 秋（9 份）：https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html
- 北大《高等数学 B》2020–2025 学生收集资料（试卷与部分个人解答）：https://github.com/zhuozhiyongde/Advanced-Mathematics-B-2022-PKU
- 清华历年微积分试卷： https://github.com/mathsdream/THU-math-source
- 清华微积分 A1 2024–2025 期末第三方题面整理：https://kmath.cn/math/papername.aspx?paperid=1398
- 清华微积分 A(2) 作业资料导航：https://book.dajiayouxuan.com/books/thu-cs-guide/ch12-freshman-spring-calculus-a-2/
- 清华课程攻略（含作业目录）：https://github.com/PKUanonym/REKCARC-TSC-UHT

## 目录

```text
book/base_101.tex   旧稿101道题和解答（可复核、可修改）
book/extras.tex     新录入题解（2017作业 + 2024期末）
book/cover.tex      原创矢量封面
book/main.tex       按章节自动合并的总册
meta/items.json     逐题稳定编号、章节、核验状态
meta/sources.csv    来源类型与授权待核清单
meta/discovered_sources.json   自动扫描后生成的 URL/SHA 清单
scripts/build_book.py  章节整理与合并
scripts/discover_sources.py 远程索引（不自动转载文件）
scripts/qa_book.py  编译与内容验收
output/main.pdf     已编译 A4 中文版
```
## 当前逐文件来源索引（2026-10-28）

`meta/verified_source_inventory_20261028.json` 新增 **154 个来源条目**：北大 2017/2021 官方作业 PDF 共 23 份；清华微积分范围的 PDF 共 89 份（其中文件名包含“期末”的 39 份，含原卷、答案或可能的重复版本）；北大高数 B 期末相关 PDF/Markdown 共 40 个；清华作业资料入口 2 处。这些数量是**候选文件或入口**，不等于新增了 154 道题，也不等于已获全部转载授权。

总册现为 **113 道有独立 LaTeX 解答的题目/小问**，其中北大 81 道、清华 32 道；每题是否完成原始 PDF 逐式复核参见 `meta/items.json`，当前多为“待原页核对”。
