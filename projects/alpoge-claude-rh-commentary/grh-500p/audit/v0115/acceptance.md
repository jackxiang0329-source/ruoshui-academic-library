# 中文字体修复与 v0.115 验收

v0.114 默认 Fandol 中文字体嵌入但 pdffonts 的 uni 为 no，可能影响部分阅读器的文字显示与提取；旧 PDF 的具体客户端故障原因未能复现。修复稿 thin_pair_zh.tex 使用显式 Noto CJK 字体，Linux 路径需安装 fonts-noto-cjk。新附录 stage_window.tex 使用字体族名称。均使用 XeLaTeX，latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error，真实退出码0，均3页。中文正文字体 pdffonts emb=yes、sub=yes、uni=yes；pdftotext 能提取中文标题及正文；六页渲染目视检查通过。未发现 Missing character、Overfull、undefined references 或 TeX 错误。修复稿 blob da214cdf63cc013fc682bda936ac4932c32afe86；新附录 blob bd268d063d9a9e7c66ce8c54d35373231af054d8，均核对本地 git hash-object。PDF 与完整日志通过当前对话交付，GitHub 本次归档源码及验收记录，不声称二进制已上传。今后中文验收应检查字体嵌入、ToUnicode、文字提取和实际渲染，不仅检查退出码。

主稿 v0.112 未改入口，未实际全量编译；全文验收仍未通过。新增命题的数学证明与源对应属局部纸面重构；真实均方、零点密度、候选计数、尾项、几何见证仍开放。独立专家尚未受邀、无意见和响应。不得宣称 GRH 已证。
