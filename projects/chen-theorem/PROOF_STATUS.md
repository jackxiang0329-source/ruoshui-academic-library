# 证明依赖与验收状态（第十六批）

本表区分独立推导、引用已知无条件定理、条件性接口、数值证书及出版验收。编号证明的数量不能代替数学正确性验收。以 `main.tex` 中稳定标签定位，不按易变的全书序号定位。

| 路线或接口 | 关键标签 | 状态及依赖 |
|---|---|---|
| 1973 定理1 | prop:chenfinal | 传统证明稿闭合；外引素数定理、Mertens、Siegel–Walfisz、Bombieri–Vinogradov、线性筛；仍需全链条审读 |
| 固定偶数移位 | prop:shiftfinal | 独立移位版本；原刊常数下标待影像核定 |
| 1978 正补偿有限组合 | prop:1978weight | 有限排序论证；原刊公式(11)由Wu定位 |
| 后续十五项组合 | prop:1978fifteen | 有限Buchstab差分及区域配对；属于Wu 2004后续发展 |
| 半水平解析及精细常数0.832 | prop:1978half827、prop:half832 | 传统证明稿闭合；额外外引Pan–Ding、Buchstab粗糙数渐近式 |
| Buchstab上界 | lem:buchstabgrid、prop:buchstaball | 延迟方程加整数网格证书，已独立复算 |
| Fouvry强水平指数 | lem:fouvryexponent | 原论文推论2(i)，局部尺度条件不能取消 |
| 筛权平方自由限制 | lem:boxroughrem、lem:greedycaps、lem:boxextend、prop:iwabox | 具体分块延拓证明；外引Lichtman记录的Iwaniec构造，未重证主项逼近；矩形应用仍待逐条复审 |
| 混合水平0.835 | prop:fouvrysliced、prop:fouvrymix835 | 数值证书已通过；局部尺度分区已给出，需核对筛权构造和全部矩形余项 |
| 全强水平0.836 | lem:fouvryprofile、prop:fouvrycert | 数值证书已通过；小乘积块的局部尺度接口尚待独立补齐；可明确外引Wu式(10.12)三个中间估计得到引用版 |

## 当前可复核的证书

- `cert_double_sieve.js`：半水平原证书。
- `cert_buchstab.js`：独立Buchstab函数上界。
- `cert_fouvry.js`：强水平积分的单侧整数证书，不验证解析接口。
- `cert_merge.js`：半水平与混合水平常数合并。
- `audit.py`：有限回归及结构、日志检查，不是Lean或独立专家验证。

## 未通过最终验收

1978年两篇原始论文及1966/1973原刊的逐页影像校勘；Iwaniec 1980原始论文全文；全书严格逐行审读；Python远端全量、XeLaTeX/Biber实际编译、Lean内核复验；出版校样。既有CI失败，日志404，不能用静态检查替代编译通过。0.832、0.835、0.836三个路线不属于新研究纪录。