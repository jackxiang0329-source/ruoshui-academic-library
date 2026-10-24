# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本

原著 Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer 2020，电子书 ISBN 978-3-030-44074-9；原书 PDF 376 页。

当前阶段：原书卷首、全部第 1 章与第 2 章、以及第 3 章第 3.1—3.2 节的中文初译源码已进入私有仓库 main（原书正文第 1—112 页相应内容）。**原书其余内容和书末答案尚未完成，不能称为全书译本。**

六轮续译已提交第 **2/6** 轮。下一个断点为第 3.3 节《椭圆曲线的阿贝尔群》，原书印刷第 112 页末、PDF 物理第 124 页末。

## 源码及核验

- main.tex：A4 XeLaTeX 主入口。引用 chapters/prelims.tex、ch1.tex、ch1_3.tex、ch1_4.tex、ch1_5.tex、ch2_1.tex、ch2_1_hill.tex，以及第 2 轮 18 个增量章节文件。
- progress.md：原著页、实际内容、六轮规划及唯一续译断点。
- quality-check.md 与 QUALITY_CONTROL.md：六类检查边界及可追溯源书勘误。
- TERMS.csv：中英数学和密码学术语表。
- qa/verify_ch1_euclid.py、qa/verify_round1_6.py、qa/verify_round2_6.py：独立数值测试。可运行 python3 qa/verify_round2_6.py。
- build.sh：三轮 XeLaTeX 编译脚本；PDF 以 GitHub Actions 实际成功产物为准，不能把推送或静态检查视为已编译通过。

用户要求仅将工程推送到 GitHub 私有仓库；不创建供下载的本地 PDF、ZIP，也不把受版权限制的原著 PDF 纳入 Git 历史。源文录入、数学审校、源码编译、PDF 视觉核验和整书终审必须分别记录。
