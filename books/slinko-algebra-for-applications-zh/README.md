# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文翻译工程

原著 Arkadii Slinko，Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression，第二版，Springer，2020；ISBN 978-3-030-44074-9（电子版）；原 PDF 376 页。

**当前中文稿覆盖：** 卷首与完整第1章，以及第2章导言及第2.1.1—2.1.3节。原书印刷正文第1—51页相应内容；第2.2节以后均待续译。属于阶段性译稿，不是完整译本。

**六轮续译进度：第1/6轮完成。下一断点为第2.2节，原书正文第51页（PDF物理第64页）。**

## 工程目录

- main.tex：A4 XeLaTeX主入口，按顺序引用 chapters/prelims.tex、ch1.tex、ch1_3.tex、ch1_4.tex、ch1_5.tex、ch2_1.tex 和 ch2_1_hill.tex。
- TERMS.csv：术语对照表。
- progress.md：逐页覆盖、精确断点和六轮任务分配。
- quality-check.md：六维质量状态；QUALITY_CONTROL.md：勘误与算术证据。
- qa/verify_ch1_euclid.py 和 qa/verify_round1_6.py：数值回归脚本。
- build.sh：XeLaTeX 编译脚本；GitHub Actions 按仓库构建规则构建 PDF。

用户要求 GitHub 私有仓库为唯一交付地址，因此不在工作电脑保存额外成品 PDF / ZIP，不将原版受版权保护的电子书提交 Git。仅成功推送 LaTeX 源码不等于远端 PDF 编译成功；以 Actions 实际状态和质检记录为准。
