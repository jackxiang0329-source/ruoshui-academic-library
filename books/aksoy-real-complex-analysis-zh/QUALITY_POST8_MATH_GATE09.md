# Aksoy 八轮后数学专项 M-09：傅里叶空间与频域微分

日期：2026-10-25。当前 GitHub 主分支中 Aksoy 中文主稿为唯一实际操作基线。原英文PDF 402 个物理页八轮阅读R不重计。

## POST8-M-025：L1(R) 傅里叶变换的 C0 性质与黎曼—勒贝格引理

新增 aksoy_fourier_c0_moments_uniqueness_post8_gate09.tex，并在 aksoy_p265_271.tex 中既有 DCT、M-07 L1平移连续、M-08 反演和参数积分之后真实接入。

在不带2π的定义85下，对f∈L1(R)，由三角不等式得 ||hat f||∞≤||f||1。对任意频移h，
\[
\sup_\xi|\widehat f(\xi+h)-\widehat f(\xi)|
\le\int|f(x)|\,|e^{-ihx}-1|\,dx\to0.
\]
由DCT得到一致连续。令a=π/|ξ|，指数平移恰好变号，得
\[
2|\widehat f(\xi)|\le\|f-f(\cdot+a)\|_1\to0
\qquad(|\xi|\to\infty).
\]
后一极限由M-07已证明的L1平移连续性给出。因此hat f∈C0(R)，并补足原书勒贝格积分习题14的Riemann—Lebesgue定理完整依据。

## POST8-M-026：频域微分的加权可积条件与反例

若f∈L1、x^mf∈L1（整数m≥0），严格使用指数差商的估计 |(e^{-ihx}−1)/h|≤|x|，由DCT逐阶得
\[
\frac{d^k}{d\xi^k}\widehat f(\xi)
=\int(-ix)^k f(x)e^{-i\xi x}\,dx,\quad0\le k\le m.
\]
每阶导数连续且满足 ||hat f^(k)||∞≤∫|x|^k|f|；有一阶矩时hat f全局Lipschitz。

独立反例f(x)=1/(1+x²)∈L1但xf∉L1。为避免借用尚在后续复分析章节的留数法，直接对h>0计算
\[
\frac{\widehat f(h)-\widehat f(0)}h
=2\int_0^\infty\frac{\cos u-1}{h^2+u^2}\,du.
\]
由DCT右导数趋于−C，其中C=2∫(1−cos u)/u² du∈(0,∞)。由于hat f偶对称，左导数为+C，故hat f在零频处不可微。说明加权可积性不能不加其他假设就直接删除；并不声称它是所有可微傅里叶变换的必要条件。

## POST8-M-027：傅里叶变换在L1上的唯一性

对f,g∈L1若hat f=hat g处处成立，令u=f−g，由M-08已证明的高斯正则化反演
\[
(u*\eta_\varepsilon)(x)
=\frac1{2\pi}\int\widehat u(\xi)e^{i\xi x}
 e^{-\varepsilon^2\xi^2/4}\,d\xi=0.
\]
该正则化公式因频域高斯因子可积而可合法Fubini，并不要求hat u∈L1。已证的L1高斯近似恒等核给||u*ηε−u||1→0，故u=0几乎处处。不能把L1等价类的唯一性错称为任意点值可恢复。

## POST8-M-028：空间导数、边界项及卷积的微分

新增 aksoy_fourier_derivative_convolution_post8_gate09.tex，按顺序接在前一新模块之后。若f在每个有限区间绝对连续且f,f'∈L1(R)，则由f'可积得两端函数极限存在，由f可积得其极限为零；在[-R,R]分部积分并令R→∞，严格得
\[
\widehat{f'}(\xi)=i\xi\widehat f(\xi).
\]
仅有几乎处处存在经典导数并不足够：f=χ_[0,1]在几乎处处经典导数0，但iξhat f(ξ)=1−e^(−iξ)一般不为零，缺少绝对连续性与跳跃边界质量。

在上述f及g∈L1情形，f连续有界使(f*g)(x)对每个x绝对存在。对a<b用f的绝对连续性与Tonelli上界||f'||1||g||1交换积分，推出
\[
(f*g)(b)-(f*g)(a)=\int_a^b(f'*g)(t)\,dt.
\]
所以f*g局部绝对连续，几乎处处导数为f'*g，且
\[
\widehat{(f*g)'}(\xi)
=i\xi\widehat f(\xi)\widehat g(\xi).
\]
证明区别频域微分与空间微分的两类前提，避免纯形式求导。

## 真实检查与门禁

本轮实从GitHub读取7个源码模块，以V8运行901项有限数学、依赖及TeX环境配对检查，全通过。另真实在独立Node v22.16.0执行数值检查共5733项，全通过，范围是高斯加权频域导数、一二阶空间导数、高斯卷积微分、频率无穷远衰减、跳跃函数边界以及非有限一阶矩的频域尖点反例。将qa_post8_math_gate09.js提交GitHub；上传版和实际独立Node复跑版的字符数均为3054，UTF16-FNV32=a21f1b89（非密码学哈希），实际Node运行5733项均通过。有限测试只是交叉验证，不是一般结论证明。

已完成：两份新增数学证明源码、主稿真实input、数值Node测试与GitHub回读。原版PDF物理402/402页R保持原纪录。未完成：全书其余数学M、逐句译校T、图文视觉F、整书XeLaTeX编译C及最终成品PDF。不得以本轮局部进展宣称出版级终验通过。
