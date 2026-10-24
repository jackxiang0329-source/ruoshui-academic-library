# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

- 原著：Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020，ISBN 978-3-030-44074-9 (eBook)。
- **当前覆盖**：原书 PDF 1—14 页的封面、版权与前言及原书目录；正文第 1 章第 1.1.1—1.1.3 节，原书正文 1—14 页，PDF 15—28 页第 1.2 节标题之前。原书其余部分尚未翻译。
- PDF 原书共 376 页。此次阶段性中文编译产生约 24 页 A4 排印 PDF，**不是全书完整译本**。

## 项目文件

- `main.tex` — XeLaTeX 主入口，A4 页型。
- `chapters/prelims.tex` — 原书扉页、题献、两版前言与原书目录的中文翻译。
- `chapters/ch1.tex` — 第 1 章已完成三小节的逐项译文。
- `TERMS.csv` — 中英数学术语表。
- `progress.md` — 精确断点与翻译覆盖台账。
- `quality-check.md`、`QUALITY_CONTROL.md` — 六类质量检查与独立勘误。
- `build.sh` — 三轮 XeLaTeX 复编脚本。

## 编译

在项目目录运行 `bash build.sh`，或运行三遍 `xelatex -interaction=nonstopmode -halt-on-error main.tex`。需 TeX Live、`ctexbook`、`manyfoot` 和中文字体；优先使用 Noto Serif/Sans CJK SC，缺少时按文件内设定回退为 Fandol 字体；西文字体优先 Liberation Serif。

原始受版权保护的 Springer 电子书未提交到 GitHub。PDF、ZIP、辅助文件均不作为 Git 源码提交，正常由 GitHub Actions 的构建产物提供。进度和勘误以本工程内台账为准。
