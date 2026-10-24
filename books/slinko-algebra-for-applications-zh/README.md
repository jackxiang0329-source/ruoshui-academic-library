# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

原著 Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020，电子版 ISBN 978-3-030-44074-9；原 PDF 共 376 页。

**当前翻译初稿范围：** 卷首、完整第 1—4 章、第 5.1 节，原著正文至第 159 页（PDF 第 170 页）。六轮计划中的**第 3/6 轮新增 16 个 LaTeX 章节文件及 75 道习题**，尚非全书译完。

**下轮准确断点：** 第 5.2 节「有限域」，从第 5.2.1 节「模 $m(x)$ 的多项式」开始，原印第 159 页末 / PDF 第 170 页末。原书的附录、习题解答、参考文献及索引均未宣称已译完。

## 工程与质量资料

- `main.tex`：唯一 XeLaTeX 主入口，按原书顺序引用所有当前章节；`chapters/` 存放逐节翻译。
- `figures/elliptic_types.tex`、`figures/elliptic_addition.tex`：PGFPlots 可编辑椭圆曲线插图。无外部位图依赖。
- `figure-audit.md`：本轮原著插图与新图对应关系及未完视觉项目。
- `TERMS.csv`：中英文统一术语。
- `QUALITY_CONTROL.md`：可追溯原书勘误及数学检查；`quality-check.md`：六类质量状态。
- `progress.md`：原著页码、文件、每轮工作、真实续译断点。
- `qa/verify_ch1_euclid.py`、`qa/verify_round1_6.py`、`qa/verify_round2_6.py`、`qa/verify_round3_6.py`：精确数值回归。
- `build.sh`：三轮 XeLaTeX 构建脚本。远端构建由 GitHub Actions 触发；**只有运行结果及 PDF 经过核验后才能标记通过**。

## 交付约定

只将源码、脚本及审校资料保存至 GitHub 私有仓库，不常规提交原著 PDF、中文 PDF、ZIP 或临时编译文件。符号/算术脚本通过不等于所有定理与习题的严谨人工审核通过；静态 TeX 检查也不等于成功的 PDF 视觉验收。
