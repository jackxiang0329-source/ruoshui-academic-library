# 《数学不可思议的优雅》中文 LaTeX 工作译稿

- **原名**：*The Unreasonable Elegance of Mathematics*
- **作者**：Stefan Steinerberger
- **原版**：Springer Undergraduate Mathematics Series / SUMS Readings，2025；ISBN 978-3-032-03814-2 / 978-3-032-03815-9；DOI 10.1007/978-3-032-03815-9。
- **源文**：用户提供的 239 页 PDF，含 19 章、参考文献与索引。
- **性质**：用户提供原书基础上的**私有、非正式、学习用途**中文译校稿。无版权公开发行许可；不上传原版 PDF，译稿不得擅自公开或商业传播。

## 当前覆盖

卷首扉页、丛书说明、献词引文、前言（PDF 物理页 1—10，著录文字覆盖；封面与出版社图标不复制）；第 1—8 章正文及各章练习（合计 3+11+8+6+12+7+8+12=67 道；原 PDF 物理页 11—101）已完成中文初译。其中图 2.1 的数字三角形由 LaTeX 表格重排；其余原版图 1.1—1.3、2.2—2.9、3.1—3.2 与章末漫画只录入中文图题及引用，**尚未接入原图或通过图像质检**。第 9—19 章与书末材料尚未初译，不是完整译本。第 4—6 章已补充部分 TikZ 可重绘数学插图，历史图、艺术图和复杂自相似图尚未齐全。

主入口：`main.tex`；中文卷首：`frontmatter.tex`；正文：`chapters/ch01.tex` 至 `chapters/ch08.tex`（第 5、7、8 章各自使用多文件 `\input` 组织，不改变章节号）。
核验：`progress.md`、`quality-check.md`、`figure-audit.md`、`terminology.md`、`errata.md`。

## 排版 / 编译

官方 ElegantBook 4.7（仓库 `templates/elegantbook/` 同源）、A4、XeLaTeX；封面为可重编译的 TikZ 矢量设计。
在本书项目目录中执行：

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

需要安装 TeX Live、ctex、Noto CJK（或 Fandol）、TikZ 等依赖。实际 GitHub Actions 与成品 PDF 构建结果以远端日志为准，**不能仅凭代码上传判断编译成功**。

## 分批推进

全书预定六批推进，但每轮必须记录确切逐页覆盖，不把“批次已经创建”误认为“对应页全部译完”。继续时从 `progress.md` 的最后可证断点增量写入。

## 图片与著作权

原书前八章的图题已尽力逐项译录。元胞自动机、生命游戏、欧几里得平行公设、L 形铺砖、海伦法矩形等数学图已以 TeX/TikZ 精确规则重绘，尚未形成逐图视觉合格证明。史料扫描、自然照片、Hilbert 曲线及多幅复杂纹样仍待在许可范围内精确移植。绝不以臆造图替换原著数学图。原图视觉一致性与包含全部插图，是独立 Q3 验收项目。

## 本批远端构建状态

2026-10-25，已新增只在 GitHub 运行的 `Steinerberger Chinese translation preview QA` 工作流，不要求在用户电脑或对话容器生成译文文件。首次 [Actions 运行 #40201771517](https://github.com/jackxiang0329-source/math_tran/actions/runs/40201771517) 报告失败，两个 job 皆无执行步骤，日志不可获取，**未能实际确认 XeLaTeX 编译通过**。这与译文是否正确是两件不同的事。

## 第 2/6 批交接：第 4—6 章

- 新增 `chapters/ch04.tex`、`chapters/ch05.tex`、`chapters/ch05a.tex`、`chapters/ch05b.tex`、`chapters/ch06.tex`，以及 `figures/ch04-*.tex`、`ch05-*.tex`、`ch06-heron-rectangles.tex`。
- 对第 5 章归纳证明的起点和第 6 章佩尔数列的原印错误作了可追溯修正，见 `errata.md` E003—E004。
- 数学源级验证：`python3 qa/verify_initial_math.py` 和 `python3 qa/verify_ch04_ch06.py`；需 GitHub CI 成功执行后，才可将自动化质检判定为通过。
- **下一页：原 PDF 物理第 102 页，第 9 章（Incorrectly Adding Infinitely Many Things）。**
- 版权和质量控制维持原规则：私有 GitHub 草稿 PR #39，尚未并入主分支；不上传原书 PDF、无本地交付产物、暂不发布正式 PDF 或 Release。

## 第 3/6 批交接：第 7—8 章

- 本批直接写入 GitHub 私有分支，不在本地生成译稿交付文件。第 7 章完整 7 节及 8 题，第 8 章完整 10 节及 12 题。
- 新增 TikZ 图：抽屉原理、友谊关系、托里拆利叠圆柱；历史图片、级数面积图及有理逼近图需要原书逐图核验。
- 有理逼近、欧拉素数级数、望远镜求和与反正切展开的原印数学错误单独记于 `errata.md` E005—E012；数学正确的修正与原著写法明确区分。
- `qa/verify_ch07_ch08.py` 已推送并加入远端 GitHub Actions 工作流。源文件检查、实数估计与精确有理数回归不等价于整书数学、插图及 PDF 出版级质检通过。
- 下一断点：原书物理第 102 页，第 9 章；正式 PDF 与全书验收仍未完成。
