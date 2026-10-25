# 《数学不可思议的优雅》中文 LaTeX 工作译稿

- **原名**：*The Unreasonable Elegance of Mathematics*
- **作者**：Stefan Steinerberger
- **原版**：Springer Undergraduate Mathematics Series / SUMS Readings，2025；ISBN 978-3-032-03814-2 / 978-3-032-03815-9；DOI 10.1007/978-3-032-03815-9。
- **源文**：用户提供的 239 页 PDF，含 19 章、参考文献与索引。
- **性质**：用户提供原书基础上的**私有、非正式、学习用途**中文译校稿。无版权公开发行许可；不上传原版 PDF，译稿不得擅自公开或商业传播。

## 当前覆盖

卷首扉页、丛书说明、献词引文、前言（PDF 物理页 1—10，著录文字覆盖；封面与出版社图标不复制）；第 1—3 章正文及各章练习（合计 3+11+8=22 道；原 PDF 物理页 11—34）已完成中文初译。其中图 2.1 的数字三角形由 LaTeX 表格重排；其余原版图 1.1—1.3、2.2—2.9、3.1—3.2 与章末漫画只录入中文图题及引用，**尚未接入原图或通过图像质检**。第 4—19 章与书末材料尚未初译，不是完整译本。

主入口：`main.tex`；中文卷首：`frontmatter.tex`；正文：`chapters/ch01.tex`、`chapters/ch02.tex`、`chapters/ch03.tex`。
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

原书第 1—3 章各图的图题均翻译；除第 2.1 图的数字表格可重排外，图像内容尚待在权利允许范围内转入私有仓库或精确重绘。绝不以臆造图替换原著数学图。原图视觉一致性与包含全部插图，是独立 Q3 验收项目。

## 本批远端构建状态

2026-10-25，已新增只在 GitHub 运行的 `Steinerberger Chinese translation preview QA` 工作流，不要求在用户电脑或对话容器生成译文文件。首次 [Actions 运行 #40201771517](https://github.com/jackxiang0329-source/math_tran/actions/runs/40201771517) 报告失败，两个 job 皆无执行步骤，日志不可获取，**未能实际确认 XeLaTeX 编译通过**。这与译文是否正确是两件不同的事。
