# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

- 原著：Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020，ISBN 978-3-030-44074-9（电子版）。
- **现有译文**：卷首（原 PDF 第 1—14 页）、第 1 章第 1.1.1—1.2.3 节（原书正文第 1—23 页，PDF 第 15—37 页的对应部分）。其中第 1.2 节包含全部三小节及两组共 20 道习题。
- **下个断点**：第 1.3.1 节《同余与费马小定理》，源书正文第 23 页、PDF 第 37 页，从定义 1.3.1 开始。
- 本书原书 PDF 共 376 页；仓库当前内容仍是阶段性译稿，**不是完整译本**。

## 文件组织

- `main.tex`：XeLaTeX 主入口，A4 版面。
- `chapters/prelims.tex`：卷首、题献、两版前言及原书目录。
- `chapters/ch1.tex`：第 1 章已翻译部分及相应习题。
- `TERMS.csv`：中英术语映射。
- `progress.md`：已覆盖范围、真实断点及其余待译范围。
- `quality-check.md` 和 `QUALITY_CONTROL.md`：六维质量记录及具体勘误。
- `qa/verify_ch1_euclid.py`：部分算术结果的独立可复验检查。
- `build.sh`：三轮 XeLaTeX 构建脚本。

## 构建与交付

在授权的构建环境运行 `bash build.sh`，或运行三遍
`xelatex -interaction=nonstopmode -halt-on-error main.tex`。
需 TeX Live、`ctexbook`、`manyfoot` 与可用的中英文字体；字体有配置好的 Noto / Fandol 回退。

依照项目约定，**只向 GitHub 私有仓库提交源码、术语表、脚本和审校台账**，不提交原著受版权保护的 Springer PDF、译稿 PDF、ZIP 或编译产生的辅助文件。PDF 如实际构建成功，应通过 GitHub Actions 的授权产物获取；不以提交成功推定远端编译或数学终审成功。

数学数值复验命令：`python3 qa/verify_ch1_euclid.py`。
