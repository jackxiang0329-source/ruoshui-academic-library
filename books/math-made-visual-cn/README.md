# Math Made Visual · 数学可视化（中文译稿）

原著 Claudi Alsina、Roger B. Nelsen，*Math Made Visual*（MAA，2006）。本书已完成 **8/8 轮翻译初稿**，采用 A4 / XeLaTeX / ElegantBook 风格的项目内兼容文类（并非官方 ElegantBook）。

**截至目前 GitHub 仅部分同步，并非全套源码。** 已提交项目目录、管理文档、排版类文件及脚本；完整的 26 个章节文件和 250 个矢量插图保存在本轮的本地完整源码 ZIP 中，尚未全部上传到 GitHub，当前不能直接在线编译。

## 目录规范

`books/math-made-visual-cn/` 对应本书。最终工程本地具有：
- `main.tex`：累计 180 页中文译稿；
- `main_round8_only.tex`：第八轮书后资料；
- `chapters/`：引言、20 章、第二部分、第三部分及书后资料；
- `figures/`：正文 209 幅插图和挑战题答案 41 组附图；
- `elegantbook.cls`、`compile*.sh`、`compile_windows.bat` 和 QA 文件。

## 增量管理和构建

遵循仓库原有约定：不提交原书 PDF、整书 PDF、历次 ZIP、LaTeX 临时文件。需要从最终源码包导入时，先运行：
```bash
python books/math-made-visual-cn/sync_from_archive.py /path/to/round8-source.zip --include-figures
```
导入功能以防误覆盖为默认，不覆盖已存在文件，若需更新同名文件应添加 `--force` 并检查差异。需要有权使用原著插图，不代表获得公开再版授权。

⚠️ 仓库通用 `.gitignore` 会过滤 `*.pdf`，因此需要单独约定插图资产管理，否则 GitHub Actions 无法成功编译。请勿以“已提交脚本”代替“源码与插图均已同步”的验收。
