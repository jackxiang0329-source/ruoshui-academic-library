# 六轮后数学专项二审 06｜2026-10-26

## 本次目标及先行材料

本轮作为六轮质检后第六次独立专项审校，重点补核 §3.3 广义帕斯卡分布的概率归一化、§3.4 习题172的原著参数顺序，并针对远端 XeLaTeX CI 的无步骤失败建立可重复的验收路径。

在任何修订前，已回读 GitHub 仓库 jackxiang0329-source/math_tran 的 main 分支：
qa/round-1.md—round-6.md、qa/post-round-6-math-01.md—05.md、
quality-check.md、progress.md，工作流 .github/workflows/build-misiewicz-probability-zh.yml、
main.tex、tools/check_translation.py，以及本轮待检的
chapters/ch03-3.tex、ch03-4.tex、ch03-4-exercises.tex、
ch08-3-exercises.tex 等。仓库文件及状态均真实可读取。

英文底本：用户此前上传的 Misiewicz (2025), A One-Semester Course on Probability，
共210物理PDF页。实际重新从用户文件读取并查看原版页图：
**物理第70页（原著印刷59页，广义帕斯卡定义）、第74页（印刷63页，Gamma形状—速率定义）、第78页（印刷67页，习题172）**。
不凭 PDF 抽取模糊字符自行臆测公式。

## M6-01｜广义帕斯卡分布的原书质量函数未正规化

原著§3.3.7，PDF物理第70页把推广后的质量函数写成
P(X=k)=Γ(k)/[Γ(r)Γ(k-r)] · p^r (1-p)^(k-r)，
r>0，p∈(0,1)，k=r,r+1,... 。

这与它之前整数r时的
P(X=k)=C(k-1,r-1) p^r (1-p)^(k-r)
不能相衔接。令 j=k-r≥0。原著公式在 j=0 处包含 Γ(0)，按通常定义无意义；
即便跳过该首点并只求和 j≥1，正质量项的总和为

Σ_{j≥1} Γ(r+j)/[Γ(r)Γ(j)] · p^r q^j
= p^r · q · (d/dq)(1-q)^(-r)
= r q / p， 其中 q=1-p。

因此它不是对所有r>0、p∈(0,1)均正规化的概率质量函数。

**严格修订**：在 chapters/ch03-3.tex 保留原有整数r等待时间模型，
然后定义失败次数 N∈N_0，其正确推广为

P(N=j)=Γ(r+j)/[Γ(r)Γ(j+1)] · p^r q^j， j=0,1,2,... 。

由广义二项式级数
Σ_{j≥0} Γ(r+j)/[Γ(r)Γ(j+1)]q^j=(1-q)^(-r)
可证明质量和恰好是1。若定义X=r+N，则
P(X=k)=Γ(k)/[Γ(r)Γ(k-r+1)]p^r q^(k-r)，k=r,r+1,... 。
此处 **Γ(k-r) 漏写 +1 是可确认的原著公式错误**。
当r为正整数时恢复经典帕斯卡等待时间；非整数r时
X为形式上的实值移位变量，而非真的“第r次成功”。

提交源码：
**eacf345021e4c7860f12dce8b99e7b127af0527b**
(chapters/ch03-3.tex)。

## M6-02｜习题172的参数顺序并非原著印误

原著第3.4.3节（物理第74页）明确规定 Gamma(a,c) 的首参数是形状、
次参数是速率；习题172（物理第78页）确实印作
“X具有Gamma(b,p)分布，Y=b^(-1)X”。

故旧中文注释“原题参数顺序与正文约定疑似不符”**不成立**：
符号b、p只是题目里选用的两个正实数，位置本身完全清楚。
按原题字面，X的密度为
f_X(x)=p^b x^(b-1)e^(-px)/Γ(b)，x>0。

变量代换 y=x/b 得
f_Y(y)=b f_X(by)=(bp)^b y^(b-1)e^(-bpy)/Γ(b)，y>0，
所以 Y~Gamma(b,bp)。

**严格修订**：撤销没有依据的“参数顺序疑点”，保留原题记法，
新增变换密度及条件性答案；不擅自把X改作Gamma(p,b)。
提交源码：
**d050bf160f9418cc9c555843bd89687b6a8c8f89**，
随后将数学显示公式移出强调命令以改善 TeX 结构：
**94bcb541979861f25dacf5ae211413e2d51170d4**。
文件 chapters/ch03-4-exercises.tex。

## CI-06｜GitHub Actions 触发存在，但没有实编译执行证据

仓库级 GitHub Actions API 列出由 main 的push触发的实际运行，
并非“未触发”。检查多个**独立**工作流：

- Misiewicz run 40265896051：failure，job 121388133952，
  runner_id=0，steps=0；其SHA对应下列工作流增强提交。
- Misiewicz run 40265792211：failure，runner_id=0，steps=0。
- 目录检查 run 40265792357：failure，runner_id=0，steps=0。
- 通用数学书构建 run 40265792191：discover failure，后续build skipped，
  先行作业runner_id=0，steps=0。
- 另一个译稿工作流 run 40264636419：同样存在无runner、无step的失败作业。
- 曾尝试读取作业日志，返回 BlobNotFound (404)，故没有可验证的
  XeLaTeX step log，也未能得到PDF artifact。

**已做代码级预备改进**：
更新 .github/workflows/build-misiewicz-probability-zh.yml：
新增识别运行器、取消过期预览并发任务、XeLaTeX完成后校验PDF文件头尾、
文件大小与SHA-256，以及无论成功失败均尝试上传TeX日志作为私有诊断artifact。
提交SHA：
**6685733053134e94fd5eafa0ed0d50515db4065b**。

**实测结果**：更新后的工作流确实触发run 40265896051，
但仍在实际执行任何步骤前失败。因此本次改进并**没有**修复
宿主运行器/账户级阻断，也不能声称新加诊断步骤实际运行过。
推断问题来自计费、Actions限制或GitHub-hosted runner只是可能性，
**尚无足以确认任一原因的系统级错误文本**。

单独创建详细检查和恢复验收手册：
qa/github-actions-build-runbook.md，
提交SHA：
**11b0bf02b01fc1e7afc85bb17af24aedbe5f2258**。
该手册要求仓库所有者查看Actions运行详情的系统错误消息、
仓库Settings → Actions以及账户Billing/Usage，再手动触发并核验
**同一commit**的XeLaTeX step、PDF校验step和私有artifact。
它不请求改支付信息、权限或把私有仓库改公开。

## 本次核验分类及真实构建结论

- 数学修订：上述两项均已依据英文原版页图、定义与公式独立确证并推送main。
- TeX静态检查：本轮只进行了源码回读、公式与环境配对；不能保证真实语法无误。
- CI工作流：GitHub接受了更新后的工作流并生成run，但job无runner和step。
- **XeLaTeX真实编译：未获得成功日志，不能认定已执行或通过。**
- **PDF成品可用性、逐页视觉排版、公式/图/索引验收：未通过。**
- 本次不在本地生成PDF、TeX打包件或其他交付物；所有修改直接在GitHub main完成。

## 下一轮和全书遗留

1. **P0：** 使用仓库所有者GitHub网页取得具体的Actions系统级阻断消息；
   在runner可用后严格按手册验收PDF。不明原因时不能继续虚报构建完成。
2. **P0：** 原著译作对外公开/出版授权未核实；继续限定私人研读。
3. **P1：** 前述数学专项仍有第7章例7.4的无理旋转收缩目标全称论断待独立数论证明。
4. **P1：** 全书375题尚未全部独立求解，章内公式、原版作者选择性提示
   与LaTeX中文术语仍需终校；本轮的专项范围仅是§3.3分布公式和习题172。
5. **P2：** PDF排版、全部公式断行、原版插图与中文动态索引仍缺可检查成品。

**本轮结论**：确认并推送广义帕斯卡分布公式勘误和习题172错误疑点撤销；
改进远端构建工作流的事后诊断能力，但由于作业未获运行器，
XeLaTeX和PDF出版排版验收仍未通过。
