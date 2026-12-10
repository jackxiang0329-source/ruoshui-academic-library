# ABC 猜想的等价形式

三千弱水杂谈 · 中文数学专题讲义。复用仓库 ElegantBook 4.7 模板，与黎曼猜想专题并列。主稿：[main.tex](main.tex)。

## 首批内容（2026-12-10）

| 编号 | 内容 | 状态 |
|---|---|---|
| 001 | 基准命题 | 统一记号 |
| 002–015 | 初等算术、高度、素数集合、限制条件、射影直线 | 14条双向推导 |
| 016–018 | 二元型、同余ABC、修正Szpiro | 3条文献型双向关系，深层定理未独立重证 |
| 019–020 | 渐近费马与互素情形弱Hall界 | 2条单向推论 |

20个专题中含1个基准、17个等价表达、2个推论；等价表达不代表17个彼此独立的证明方法。001–020已提交并回读编号与方向段落。尚未取得实际XeLaTeX成功记录，尚未独立专家终审。

## 后续编排与质量控制

目标为100个专题，不预先承诺100个不同的严格等价命题。分五批，每批20个；逐条登记等价、加强、推广、推论或类比。下一批优先核查非高度整除的限制、Belyi映射、数域高度、模度数、椭圆曲线局部估计等原始文献。若逆向不能证明，必须明确分类，不以符号改写冒充新定理。深层引用需定位原始定理；当前016、018的引用仍须补充原始论文定位。

## 编译

在本目录中，使用完整TeX Live、XeLaTeX与Noto CJK或Fandol字体：

```sh
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

封面以TikZ自绘，正文水印为“三千弱水杂谈”。未编译或未视觉核验的版本不作出版定稿声明。

## 本轮质检记录

- 主稿提交：[79cc1a8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/79cc1a864205dd708056cc6f92ba71e0f0947f27)。远端回读20条连续编号、正反向各17段；提交前环境配对检查通过。
- [audit.py](audit.py)已提交；独立等价整数算法实测831组完全幂变换（2≤c≤30，2≤k≤4），恒等式、互素性和根基上界全部通过。这不是ABC猜想的证明。
- [独立构建工作流](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/workflows/abc-equivalents-build.yml)已提交，运行48493133459返回completed/failure；未定位失败原因，未取得PDF编译成功证据。
