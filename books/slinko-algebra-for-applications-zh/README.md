# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

原著 Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020，电子版 ISBN 978-3-030-44074-9；原 PDF 共 376 页。

**当前连续初译范围：** 卷首、完整第 1—6 章，原著正文至第 190 页（PDF 第 201 页）。六轮计划中的**第 4/6 轮新增 10 个 LaTeX 章节文件及 41 道习题（含正文习题 5.2.1）**；原书共 376 页 PDF，尚非全书译完。

**下轮准确断点：** 第 7 章《纠错码》开篇，原印第 191 页 / PDF 第 202 页，须先覆盖章节题记、二元对称信道示意和 7.1 节。原书后部习题解答、附录、参考文献及索引未宣称完成。

## 工程与质量资料

- `main.tex`：唯一 XeLaTeX 主入口，按原书顺序引用所有当前章节；`chapters/` 存放逐节翻译。
- `figures/elliptic_types.tex`、`figures/elliptic_addition.tex`：PGFPlots 可编辑椭圆曲线插图。无外部位图依赖。
- `figure-audit.md`：本轮原著插图与新图对应关系及未完视觉项目。
- `TERMS.csv`：中英文统一术语。
- `QUALITY_CONTROL.md`：可追溯原书勘误及数学检查；`quality-check.md`：六类质量状态。
- `progress.md`：原著页码、文件、每轮工作、真实续译断点。
- `qa/verify_ch1_euclid.py`、`qa/verify_round1_6.py`、`qa/verify_round2_6.py`、`qa/verify_round3_6.py`：已存在的第 1—3 轮精确数值回归。第 4 轮拟新增 QA 脚本写入被工具安全状态拦截，尚未验证成功，不得加入 CI 引用。
- `build.sh`：三轮 XeLaTeX 构建脚本。远端构建由 GitHub Actions 触发；**只有运行结果及 PDF 经过核验后才能标记通过**。

## 交付约定

只将源码、脚本及审校资料保存至 GitHub 私有仓库，不常规提交原著 PDF、中文 PDF、ZIP 或临时编译文件。符号/算术脚本通过不等于所有定理与习题的严谨人工审核通过；静态 TeX 检查也不等于成功的 PDF 视觉验收。
