# 数学分析中的极限、级数、连分数与积分

历史稿从 `math-book-translations/图书翻译/数学分析中的极限级数和连分数积分/` 迁入：**原始文件 9/11 份已通过 Git SHA 对应核验**；原文件包括中文主 TeX、content.tex、提取文本、排版类和工作用脚本。未迁的是两份超过当前 GitHub 连接可完整读取限制的 PDF：`数学分析中的极限级数和连分数积分.pdf`（1,347,637 字节）及 `数学分析里面的极限级数和连分数积分（英文版）.pdf`（1,690,904 字节）。

原始 TeX 和目录保持不变；`main.tex` 是新增统一构建入口，未在新仓库完成 XeLaTeX、数学内容、PDF 视觉与出版许可验收。原仓库保留。 [进度](progress.md) · [QA](quality-check.md)。

## 2026-10-29：便携式 PDF 诊断入口

已将三个使用固定 Windows 用户绝对路径的临时辅助程序 `src_tex/_diag.py`、`src_tex/_probe.py`、`src_tex/_render_pages.py` 合并为 `src_tex/pdf_diagnostics.py`，保留日志报错／缺字检查、PDF 第181—300页文本探测及指定页绘图功能，改为明确指定本地输入文件。旧版可由 Git 历史恢复。

```sh
python3 src_tex/pdf_diagnostics.py log build1.log
python3 src_tex/pdf_diagnostics.py probe original.pdf --start 181 --end 300
python3 src_tex/pdf_diagnostics.py render original.pdf 181 182 --output-dir ./pages
```

原书 PDF 缺件状态、数学与排版质检结论均未更改。

## 公共排版依赖（2026-12-16）

原 `elegantbook.cls` 的实体内容现由 [根公共模板](../../../../vendor/shared-book-assets/elegantbook-a4306b38.cls) 唯一维护（原 Git Blob SHA：`a4306b38e6bb78e46836f17f8760fa3b8693c30f`），项目原路径保留相对 Git 符号链接。上文迁移核验数字为历史记录；整理前原件见提交 `decde41d2b7e2e353aee6d80f59acd6f6441017d`。Windows 需支持 Git 符号链接，独立打包须解引用。未执行整书复编，不改变现有迁移或质量状态。
