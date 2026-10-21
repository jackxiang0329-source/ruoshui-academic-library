# GitHub 云端编译说明

本书无需在用户电脑安装 TeX，也无需在电脑保存中间 PDF、ZIP 或原书图片文件。

1. 在私有仓库中编辑 `books/math-made-visual-cn/chapters/*.tex` 或 `main.tex` 并提交到 `main`。
2. GitHub Actions 的 `build-pdf.yml` 为本书运行 `restore_figures.sh`，拼接 `figure-assets/figures.tar.gz.part001` 至 `part017`，核验 SHA-256，还原 250 组矢量 PDF。
3. 工作流安装 Noto CJK、Liberation 及 DejaVu 字体，以 XeLaTeX/latexmk 排版 A4 文档。
4. 编译成功后自动将全书 PDF 上传到 Actions artifact，并更新 `book-math-made-visual-cn-latest` Release 中的 `math-made-visual-cn.pdf`。
5. 见本书 README 中的固定 Release 链接。

本书主构建经 GitHub Actions run `39597177625` 验证成功（XeLaTeX、artifact、Release 均成功）。同一次工作流中其他图书的失败不影响本书的构建结论。

可选：在自己已安装 XeLaTeX 和所需字体的环境，执行 `bash compile.sh`；它会在缺图时自动还原图形文件后编译。**无需向 Git 提交恢复生成的 `figures/*.pdf`。**

请勿上传原书完整 PDF、任何 API 凭证、生成的 PDF 或 ZIP 包。
