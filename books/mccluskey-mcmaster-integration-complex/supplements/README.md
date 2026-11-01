# 第10章章末习题：译者独立补充题解

本目录属于**可编辑独立增补资料**，不属于 McCluskey–McMaster（OUP, 2022）原著所附答案。原著PDF第262–264页（印刷249–251页）§10.6的**18道原编号习题**已分为两份原创中文LaTeX完整写出推导。原著题目和章节正文仍在 `../chapters/ch10-exercises.tex`，没有被替换或改号。

| 独立文稿 | 编号 | 本地独立XeLaTeX实际编译 |
|---|---|---|
| [ch10-exercises-01-09-solutions.tex](ch10-exercises-01-09-solutions.tex) | 1—9 | A4，3页 |
| [ch10-exercises-10-18-solutions.tex](ch10-exercises-10-18-solutions.tex) | 10—18 | A4，4页 |

**复编命令**（需要TeX Live + XeLaTeX、ctex）：

```bash
cd books/mccluskey-mcmaster-integration-complex/supplements
latexmk -pdfxe -interaction=nonstopmode -halt-on-error ch10-exercises-01-09-solutions.tex
latexmk -pdfxe -interaction=nonstopmode -halt-on-error ch10-exercises-10-18-solutions.tex
```

**数值与解析双重检查：** `../scripts/check_ch10_exercise_supplement_01_09.py` 以标准库Simpson/三角代换核验第2—9题；`../scripts/check_ch10_exercise_supplement_10_18.py` 对第10、11题复留数、第12、15题有限极点配对主值、第13、14题恒等式及第16—18题指数与高斯积分作独立检查。两份检查已同步接入线上和线下全册构建前置检查链。

**数学术语：** 第12、14、15题实轴上有真极点，须取有限奇点附近的柯西主值；第7、8、9、16、17、18题虽然原题可能写CPV，实际上普通绝对收敛；第10、11、13题通常按振荡的条件收敛积分理解。详见[18题专项质检报告](../qc-ch10-exercises-18-solutions-20261101.md)。

**正式验收边界：** 本次在本地实际编译两份独立LaTeX并逐页检查合计7页A4中文PDF，字体均嵌入、页码与公式未见截断；并把源码推送私有GitHub。**这一结果不等于最新完整11章书稿`main.tex`成功编译，也不等于全书此前127道章末题均已获得解析**。当前新增解决的是第10章18道题的第一版编辑性补充解析。
