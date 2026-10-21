# 《数学可视化：用图像理解数学》中文翻译工程

原著：Claudi Alsina、Roger B. Nelsen，*Math Made Visual: Creating Images for Understanding Mathematics*（MAA, 2006）。

**状态：8/8 轮翻译与排版初稿已完成；GitHub 云端源码已同步并通过 XeLaTeX 构建。** 尚未完成全书逐题严格数学终审，也不代表已取得公开发行授权。

- `main.tex`：引言、第一部分第 1—20 章、第二部分课堂可视化、第三部分挑战题提示与解答、参考文献、主题索引及作者说明。
- `chapters/`：各章可直接编辑的中文 LaTeX 正文。
- `elegantbook.cls`：自包含的 ElegantBook **风格**兼容实现（基于 ctexbook；不是官方 ElegantBook）。
- `figure-assets/`：250 组原书矢量插图的 17 个归档分段，已直接保存在 GitHub；不是原书的整本 PDF。
- `restore_figures.sh`：自动验算 SHA-256、还原 `figures/*.pdf` 并核对数量；GitHub Actions 已自动执行。
- `compile.sh`：从仓库克隆后也可自动恢复插图、三轮 XeLaTeX 编译。
- `ROUND8_QA.md`、`quality-check.md`：质检状态及保留的问题。

## 云端使用（推荐，不占用你的电脑存储）

对 `books/math-made-visual-cn/` 中的源码提交修改后，仓库的 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions/workflows/build-pdf.yml) 自动解包矢量插图、安装中文字体、编译 A4 PDF，再发布到固定的 [Release](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-math-made-visual-cn-latest)：

`https://github.com/jackxiang0329-source/math_tran/releases/download/book-math-made-visual-cn-latest/math-made-visual-cn.pdf`

项目是**私有仓库**；只有有权限的账号能查看源文件或 Release 文件。本仓库不将历轮生成的 PDF、原书扫描 PDF 或压缩交付包纳入版本控制。

## 原书和翻译说明

原版图示仍保留部分原有字母与数学标识。书后主题索引标出的页码为**原著页码**；提供的 190 页原书 PDF 缺少原目录列出的作者简介页，因此作者资料据原书其他页面整理，未补造缺页内容。

原书及插图仍受版权保护；此处的译稿与图示用于个人学习、对照校订、非公开版本维护和排版研究，并不表示已获得公开传播、改编出版或商业发行许可。

## GitHub 自动源码质检

`restore_figures.sh` 在还原、校验 250 组插图后，自动运行 `validate_sources.py`：检查 20 章及书后各部分是否缺失、插图文件引用、LaTeX 重复标签和未定义引用，以及书后索引是否出现纯数字伪词条。该检查在 GitHub Actions 编译前进行；它不能代替人工核对数学证明、译文与图像内容。
