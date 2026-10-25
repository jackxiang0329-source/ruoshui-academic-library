# 《数学不可思议的优雅》中文 LaTeX 工作译稿

- **原名**：*The Unreasonable Elegance of Mathematics*
- **作者**：Stefan Steinerberger
- **原版**：Springer Undergraduate Mathematics Series / SUMS Readings，2025；ISBN 978-3-032-03814-2 / 978-3-032-03815-9；DOI 10.1007/978-3-032-03815-9。
- **源文**：用户提供的 239 页 PDF，含 19 章、参考文献与索引。
- **性质**：用户提供原书基础上的**私有、非正式、学习用途**中文译校稿。无版权公开发行许可；不上传原版 PDF，译稿不得擅自公开或商业传播。

## 当前覆盖

卷首扉页、丛书说明、献词引文、前言（PDF 物理页 1—10，著录文字覆盖；封面与出版社图标不复制）；第 1 章正文与第 1.4 节三道练习（PDF 物理页 11—14）已录入中文初译。第 1 章三幅原图仅有中文图题文字，**图形尚未移植，不视为插图验收完成**。后续章节未录入，不是完整译本。

主入口：`main.tex`；中文卷首：`frontmatter.tex`；正文：`chapters/ch01.tex`。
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

原书图 1.1—1.3 的图题均翻译；图片内容尚待在权利允许范围内转入私有仓库或精确重绘。绝不以臆造图替换原著数学图。原图视觉一致性与包含全部插图，是独立 Q3 验收项目。
