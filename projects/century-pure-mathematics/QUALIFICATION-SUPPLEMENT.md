# 六项资格风险续审：C058、C102、C199与C336
基线：73b40806c19101bc633c7c3950efcacabc65cc89。2026-12-05。本文是原100章之外的编辑审查及独立补证，不是正式入选名单。此前C020、C049、C052审查结论不变。

## 一、C058与新增C336的替换比较
Nash, Equilibrium points in n-person games, PNAS 36(1), 48–49 (1950)，https://doi.org/10.1073/pnas.36.1.48 。本轮实际读取出版者电子正文：原文以凸值闭图对应调用角谷固定点，另给二人零和推论。已存在的主稿证明不重复录入。两页原刊图像沿用此前记录，不声称本轮重新核图。

新增比较对象C336：Shizuo Kakutani, A generalization of Brouwer's fixed point theorem, Duke Mathematical Journal 8(3), 457–459 (1941)，DOI https://doi.org/10.1215/S0012-7094-41-00838-4。大学托管原刊扫描 https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/kakutanioriginal.pdf 已取得，三页（原刊457–459页）逐页核图；定理1及证明、一般有界闭凸集推论、定理2共同点定理、定理3极小极大及证明均已核。原刊证据由D级升级为B级（仅指该文三页原刊及上述定理，不代表独立专家审核）。CiNii DOI书目记录 https://cir.nii.ac.jp/crid/1362825896199589888 交叉核对出版信息。Nash 1950原刊第48–49页直接引用Kakutani 1941，并以其固定点定理证明有限多人均衡存在，构成直接后续使用证据。C336仍为比较候选而非正式候补；七维评分继续待核。纯数学主线优先比较C336，C058则有独立的有限多人均衡存在命题，不能简单说成固定点定理本身；保留其数学应用及历史背景，不预先删除原章。

### 编者补证：支持集分层与非零和均衡的非凸性
设有限博弈各纯策略集合为 $S_i$，混合策略 $x_i$，纯策略偏离收益 $a_{is}(x_{-i})$。对每一非空支持集合 $T_i\subseteq S_i$，引入实数 $v_i$。下列系统与支持恰为 $T_i$ 的均衡等价：
\[
x_{is}>0\ (s\in T_i),\quad x_{is}=0\ (s\notin T_i),\quad
\sum_{s\in T_i}x_{is}=1,\qquad
a_{is}=v_i\ (s\in T_i),\quad a_{is}\le v_i\ (s\notin T_i).
\]
证明：均衡的自身期望是各纯策略收益的加权平均；若一个正权项严格小于最大收益，平均值严格小于最大值，与最优反应矛盾。反向，所有支持内收益相同且不小于其余收益，任意偏离的凸组合不超过 $v_i$。因此等价。偏离收益是有限多项式；所有支持类型有限。消去 $v_i$ 可直接选一个 $s_i\in T_i$ 代入 $v_i=a_{is_i}$，故均衡集合是有限个半代数集合之并；不需调用量词消去。各支持层不必闭，但全体由连续不等式 $a_{is}(x_{-i})\le U_i(x)$ 刻画，故紧。该结论是编者现代补充，不归于1950原文。

两人各有两策略 $A,B$，两人共享收益矩阵 $\left(\begin{smallmatrix}2&0\\0&1\end{smallmatrix}\right)$。设选择 $A$ 的概率分别 $p,q$。第一人的纯策略收益差为 $3q-1$，第二人为 $3p-1$。若一人严格混合，则对手概率为 $1/3$，对手也严格混合，进而双方均为 $1/3$。若一人纯选 $A$，另一人唯一最优为 $A$；纯选 $B$ 同理。因此全部均衡恰为 $(0,0),(1,1),(1/3,1/3)$。这同时说明均衡不必唯一、集合不必凸、混合均衡不能仅枚举纯均衡。无须数值或存在定理即可验算此例。

### 编者补证：凸值不可省与近似不动点的误差界
令 $K\subset\mathbb R^d$ 非空紧凸，$F:K\rightrightarrows K$ 闭图、非空凸值。对任意 $x\in K$ 和 $\eta>0$，存在 $\delta>0$，使 $\|z-x\|<\delta$ 蕴含 $F(z)\subset F(x)+B(0,\eta)$。否则可取 $z_n\to x$、$y_n\in F(z_n)$ 距 $F(x)$ 至少 $\eta$；紧性取子列、闭图得极限在 $F(x)$，矛盾。注意这是逐点控制而非全局Hausdorff连续。
若 $x_n\to x$，$x_n=\sum_j\lambda_{nj}y_{nj}+e_n$，$\lambda_{nj}\ge0$、$\sum_j\lambda_{nj}=1$，$y_{nj}\in F(z_{nj})$ 且 $\max_j\|z_{nj}-x_n\|\to0$、$e_n\to0$，则对任意 $\eta$，充分大 $n$ 的所有 $y_{nj}$ 均在 $F(x)+B(0,\eta)$；凸性推出其凸组合仍在该集合，故 $\operatorname{dist}(x_n,F(x))\le\eta+\|e_n\|$，取极限得 $x\in F(x)$。该引理允许网格求解误差，但不提供普遍收敛速率。
单值情形与Brouwer相容；非凸值反例是 $[0,1]$ 上 $x<1/2$ 映至 $\{1\}$，$x>1/2$ 映至 $\{0\}$，中点映至 $\{0,1\}$。图闭但无固定点。与主稿现有固定点证明的区别：此处给出带残差的统一极限判据。

## 二、C102研究公告资格与相对同调补证
1945原刊： https://pmc.ncbi.nlm.nih.gov/articles/PMC1078770/ ；本轮重新读取都灵大学托管电子文字 https://math.i-learn.unito.it/pluginfile.php/73008/mod_resource/content/1/Eilenberg-Steenrod.pdf 。117页导言将完整展开留给未来专著；118–119页给七条公理及复形唯一性；原刊出版者书目与PubMed https://pubmed.ncbi.nlm.nih.gov/16578143/ 一致。截图1、3返回登录页，本轮未取得新图像；沿用旧四页核图记录。Cambridge后续重刊介绍 https://www.cambridge.org/core/books/abs/algebraic-topology/an-axiomatic-approach-to-homology-theory/493BBD8DE543D0A904BAF3714D35A7EE 明确其为公理化方法的早期公告。独立概念创新明确，但完整证明与1952专著的归属须严格分开；暂缓正式遴选，不把公告和专著合并为一篇。

### 编者补证：相对群比较中的五引理归约
令 $(X,A)$ 为有限单纯复形及子复形，$H,H'$ 为两套同调理论。假设已构造自然变换 $\phi$，它与边界同态交换，并且在所有有限复形的绝对群上为同构。则相对群上的 $\phi_n(X,A)$ 为同构。以下不假设该自然变换自动存在。
写两行正合列
\[
H_n(A)\xrightarrow{i}H_n(X)\xrightarrow{j}H_n(X,A)
\xrightarrow{\partial}H_{n-1}(A)\xrightarrow{i}H_{n-1}(X)
\]
及带撇对应行。设 $\phi(c)=0$，则 $\phi(\partial c)=0$，左端绝对群同构推出 $\partial c=0$；故 $c=j(b)$。于是 $j'\phi(b)=0$，存在 $a'\in H_n'(A)$ 使 $i'(a')=\phi(b)$。由满射取 $a$ 使 $\phi(a)=a'$，由交换性及单射得 $b=i(a)$，故 $c=0$。
反向取 $c'\in H_n'(X,A)$；由满射取 $d\in H_{n-1}(A)$ 使 $\phi(d)=\partial'c'$。由右端单射得 $i(d)=0$，故取 $c$ 使 $\partial c=d$。此时 $\partial'(c'-\phi(c))=0$，存在 $b'\in H_n'(X)$ 使 $j'(b')=c'-\phi(c)$。取 $b$ 使 $\phi(b)=b'$，则 $\phi(c+j(b))=c'$。对 $n=0$ 使用负维群为零的约定，论证同样成立。
边界：仅有绝对群的逐对象同构不足以建立相对自然变换，仍需链级构造或由公理给出的自然比较；不得将此归约冒称原刊第5节一般唯一性定理全部证明。

### 检验例：相对群保留附着次数
对于由一个圆 $S^1$ 添一个二胞腔得到的有限CW复形 $X_m$，附着映射度数为整数 $m$，令 $A=S^1$。使用标准胞腔同调定理（外部输入）有 $H_2(X_m,A;\mathbb Z)=\mathbb Z$、$H_1(A)=\mathbb Z$，连接同态为乘 $m$（方向选择改变整体符号，不影响核余核）。正合列给
\[
H_2(X_m;\mathbb Z)=\ker(\mathbb Z\xrightarrow{m}\mathbb Z),\qquad
H_1(X_m;\mathbb Z)=\operatorname{coker}(\mathbb Z\xrightarrow{m}\mathbb Z).
\]
当 $m=0$ 两群均为 $\mathbb Z$；当 $m\ne0$，前者零、后者为 $\mathbb Z/m\mathbb Z$。这不是原刊附着理论证明，而是现代例子，展示必须核对连接同态的自然性，不能只比较各群的秩。

## 三、C199会议论文原创资格与定量边界
原刊电子文本 https://digicoll.lib.berkeley.edu/nanna/record/112840/files/math_s3_v2_article-08.pdf?registerDownload=1&version=1&withMetadata=0&withWatermark=0 ：113–116页、本轮重读条件C、定理1、引理1，以及121–122页唯一性结束与有限质量判据。截图0、3失败；不声称视觉核验。原文明确讨论一般可数生成可测空间，定理1给非零 $\sigma$ 有限平稳测度的存在、至正比例唯一及对参考测度正集的正性；不要求概率归一化。原刊含实际证明而非仅报告结果。1960年俄译与1956年原文关系见 https://www.mathnet.ru/php/archive.phtml?jrnid=mat&option_lang=eng&paperid=125&wshow=paper 。后继证据为Baxendale 2011 https://doi.org/10.1214/10-AOP594 第2节及定理2.1，辅助文章电子索引支持后续归属，非本轮全文核图。初步建议C199继续列优先入选比较：会议论文身份不自动等于无证明报告；本项已有完整研究论文结构、明确新定理及证明。是否允许经正式出版的原创会议论文进入100篇，仍须按全书一致政策审议，不提前锁定。

### 编者补证：游程积分与有限质量判据
设返回集 $A$ 上返回核有平稳概率 $\pi_A$，$\tau=\inf\{n\ge1:X_n\in A\}$ 从 $\pi_A$ 出发几乎处处有限。设已由主稿证明游程占据测度 $\mu(B)=\mathbb E_{\pi_A}\sum_{j=0}^{\tau-1}\mathbf1_B(X_j)$ 为非零 $\sigma$ 有限平稳测度，且唯一至正倍数。则对非负可测 $f$，
\[
\int f\,d\mu=\mathbb E_{\pi_A}\sum_{j=0}^{\tau-1}f(X_j).
\]
从指标函数出发，经非负简单函数线性组合、单调收敛即证。若 $f$ 可积，则对正负部分分别使用此式，绝对值的游程和可积，允许求差。特别地 $\mu(E)=\mathbb E_{\pi_A}\tau$；因此有限质量等价于平均返回时间有限，且归一化后的平稳概率满足
\[
\pi(A)=\frac1{\mathbb E_{\pi_A}\tau},\qquad
\pi(f)=\frac{\mathbb E_{\pi_A}\sum_{j<\tau}f(X_j)}{\mathbb E_{\pi_A}\tau}.
\]
这里 $\mu(A)=1$ 因为首次正时刻返回之前仅初态在 $A$。反向若存在平稳概率，由已证唯一性它是 $\mu$ 的正倍数，所以 $\mu(E)$ 有限。这个比例公式并非路径逐次游程独立假设；返回链一般相关，不能直接套独立同分布强大数定律。
若另有固定整数 $L\ge1$ 和 $\epsilon>0$，使每点在未来 $1,\ldots,L$ 步访问 $A$ 的概率至少 $\epsilon$，则由Markov性
\[
\mathbb P_x(\tau>kL)\le(1-\epsilon)^k,\qquad
\mathbb E_x\tau=\sum_{n\ge0}\mathbb P_x(\tau>n)\le L/\epsilon .
\]
对 $\pi_A$ 积分得 $\pi(A)\ge\epsilon/L$。这是足够条件，不是常返的必要条件，也不推出总变差收敛（周期二链即反例）。

## 四、质检与后续
- 已逐式核对上述独立补证的假设、极限、正合性、符号及边界；未进行独立专家审核或Lean验证。
- 原刊资格分开记录；C058、C102、C199均保留原试稿，C336仅新增比较候选。不得将阶段建议计为正式入选或正式候补。
- 本文件为Markdown数学补证，尚未合并到主稿；实际XeLaTeX未执行。原有100章与习题计数不变。原刊截图失败按实记录，不升级证明证据。


## 后续合稿状态（2026-12-05）

本文件保留上一轮证据与编辑审查记录。三项数学补证已合并至主稿 C058、C102、C199 的严格证明节；另新增近似均衡支持质量估计、三元组正合列追图、有限有序单纯复形对的相对骨架自然同构、统一命中条件的二阶矩与指数矩。C102增加习题13–15及解析；主稿不增章。证据等级与正式遴选不变；实际编译仍待验证。


## C336 原刊全文与证明链核验（2026-12-06）

### 原刊身份与页面

- Shizuo Kakutani, “A generalization of Brouwer's fixed point theorem,” *Duke Mathematical Journal* 8(3) (1941), 457–459.
- DOI：10.1215/S0012-7094-41-00838-4。
- 原刊全文扫描：<https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/kakutanioriginal.pdf>。
- 原刊第457、458、459页均已逐页核图；第457页记载收稿日期1941年1月21日。CiNii DOI书目记录与卷期、页码及出版年相互支持。

### 定理与证明逐页对应

1. **定理1（第457–458页）**：有限维闭单纯形 \(S\) 上的上半连续多值映射 \(\Phi\)，若每个值 \(\Phi(x)\) 是非空闭凸子集，则存在 \(x_0\in\Phi(x_0)\)。原刊先用第 \(n\) 次重心细分，在每个顶点 \(x^n\) 选取 \(y^n\in\Phi(x^n)\)，再作分片仿射延拓 \(\varphi_n:S\to S\)。由 Brouwer 定理取 \(x_n=\varphi_n(x_n)\)。
2. **极限步骤（第458页）**：选含 \(x_n\) 的小单形 \(\Delta_n\)，记顶点 \(x_i^n\) 及重心系数 \(\lambda_i^n\)。重心细分网格直径趋零，故沿收敛子列有 \(x_i^n\to x_0\)。令 \(y_i^n=\varphi_n(x_i^n)\in\Phi(x_i^n)\)，并取子列使所有 \(y_i^n,\lambda_i^n\) 收敛。闭图（等价于本文采用的序列上半连续条件）给出 \(y_i^0\in\Phi(x_0)\)；系数非负且和为1，凸性遂给 \(x_0=\sum_i\lambda_i^0y_i^0\in\Phi(x_0)\)。这里必须保留 \(y_i^n\in\Phi(x_i^n)\) 的下标，不能误写成 \(y_i^n\in\Phi(x_n)\)。
3. **一般凸集推论（第458页）**：将任意有界闭凸集 \(K\) 包含于单纯形 \(S'\)，取连续收缩映射 \(\psi:S'\to K\)，对 \(\Phi\circ\psi\) 使用定理1。欧氏空间最近点投影给出所需连续收缩映射。
4. **定理2（第458页）**：若 \(U,V\subset K\times L\) 闭，且相应截面非空、闭、凸，则二者有公共点。构造 \(\Phi(x,y)=V_y\times U_x\)，其值非空闭凸且图闭，应用一般凸集版本的定理1。
5. **定理3（第459页）**：若连续函数 \(f:K\times L\to\mathbb R\) 的 \(y\)-次水平集及 \(x\)-超水平集均凸，则
   \[
   \max_{x\in K}\min_{y\in L}f(x,y)
   =\min_{y\in L}\max_{x\in K}f(x,y).
   \]
   取 \(U,V\) 为逐行极小点与逐列极大点的图像；连续性、紧性给闭图及非空截面，水平集凸性给截面凸，再由定理2取得鞍点。

### 逻辑边界及历史关系

原刊定理1的证明明确调用 Brouwer 固定点定理；还使用重心细分网格直径趋零、紧致性、有限维凸组合及闭图极限。一般凸集推论使用连续收缩映射；定理3使用极值存在性。以上外部输入均已单独标明，不把原刊证明描述为无前提的自足证明。

原刊导言明确说本文旨在推广 Brouwer 定理，并说明该推广蕴含 von Neumann 在博弈论及数学经济学中的定理；参考文献列 KKM 1929、von Neumann 1928/1937及 Wallace。Nash 1950 的原刊《Equilibrium points in n-person games》PNAS 36(1), 48–49，DOI 10.1073/pnas.36.1.48，脚注直接引用 Kakutani 1941；正文用最佳反应对应的凸值和闭图调用 Kakutani 定理得到均衡。该证据证明直接后续使用，不单独证明全部长期影响或历史认可。

### 资格处理

C336原刊证据由D级升为B级，范围仅限原刊三页、定理1–3及其原文证明核验。七维遴选分值仍全部待核；不因取得原文自动填分。C336仍是C058的比较候选，不计入100篇正式入选或50篇正式候补，也不自动替换C058。独立专家复核、Lean形式化及全书XeLaTeX编译均未完成。


## C336替换比较试稿（2026-12-06）

已建立独立文件 C336-replacement.tex，按本项目章节结构完成14节、15道习题及15份对应解答。内容包括原刊定理1的重心细分证明、任意有限维闭凸域扩展、闭凸截面交集定理、极小极大定理、非凸值反例及Nash有限博弈的后续应用。原刊结论与后续应用分开归属；外部输入Brouwer固定点定理、有限维紧致性、欧氏最近点投影均明示。

该文件只作C058的独立替换比较材料，未输入100章主稿，故正式章数仍100；C336七维评分仍待核，不计正式入选或正式候补。结构由审计器单独检查；当前尚无该文件的独立XeLaTeX编译、Lean验证或专家复核。
