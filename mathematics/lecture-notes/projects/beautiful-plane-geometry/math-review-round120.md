# 第120轮：精选去重、折弦定理与插图版面修订

## 基线、提交及替换映射
基于第119轮 main.tex blob a5c6dff4008b5057dc7e7917cc820554b8bb9c6e，本地与远端一致。
代码提交 e44268500574928edd1cdbe3e53efd26604e4206，最终 main.tex blob f32d09e50bf30f304b06f7feac1d8eb3ab63e2d0。使用带预期HEAD的单次引用更新，八个修改或新增文件逐个核对本地和远端Git blob哈希；远端300幅正文图，旧图已从正文图目录移出。
- 044/045：旧045是044严格嵌套圆闭合定理的同心特例，证明还是044的构造基础。将完整旧证明迁入044；旧045正文和图源分别归档 archive/round120-045-steinerclosure.tex 和 archive/round120-steinerclosure-figure.tex。旧编号语义改为新经典命题；唯一旧045正文回引（044）已删除，目录、依赖和索引同步。历史审校记录原样保留。
- 新045：阿基米德折弦中点定理。对象为圆上依弧序的三个点与弧中点，核心为折线长度平分，与圆链闭合不同。证明利用外角平分线反射、垂直平分线，包含两弦相等情形。新图 brokenchord.tex。
- 文献：实际阅读 MathWorld https://mathworld.wolfram.com/ArchimedesMidpointTheorem.html 与 Cut-the-Knot https://www.cut-the-knot.org/Curriculum/Geometry/BrokenChord.shtml 的命题及归属说明；均为二手资料，传统阿基米德归属不等于已确认原始出处。目录标记二手命题核对，不冒称L4。
- 210图注由“原点”改为“点P与其反演像Q”，避免把任意P误认作坐标原点。
- 266的不可见求交路径使用overlay，避免构造用延长线扩大图形边界；实际画布由历史462×297.1pt降至189.84×130.29pt，几何坐标不变；新图清楚，证明和配图已同在PDF第47页。

## 其他候选组的初步内容判断
079/080/159：多边形投影积分、常宽周长专门结论及严格包含的定量周长差分别有独立教学价值；158/161：多边形扇形分解与一般凸体逼近为同一公式的不同层次，158同时有最近点投影与分离结论，列为下一批合并或重新定位候选。144/145/146/255：本原面积、面积拓扑计数、伸缩计数多项式及整数分解各有不同核心结论，暂保留；110/221/241/277：同心显式旋转、非同心旋转数单调、一般嵌套椭圆以及反射轨道焦散的核心差异须保留，后续审查内容重复段。上述只是本轮初步精选判断，不宣称这些组独立终审完毕。

## 实际测试与编译
- 本地 python3 audit.py --require-all-figures 通过：300条、15章、300幅实际图源、274条不同显式引用，无环。
- 复跑第119轮所列107个历史脚本及 verify_round119.js、verify_round120.js 共109个Python/JS脚本，全部退出0。新增专项脚本51409次比较：852组折弦构型（含跨半圆的弧）、弧中点及反射投影，n=3至64的同心圆链全部成对间距；近似比较容差1e-9*max(1,|a|,|b|)，间距下限容差1e-12。有限数值不能替代证明。
- 实际 audit_figures.py --output /mnt/data/geometry120-figures --only brokenchord vanaubelcevian --render --jobs 2，2/2独立单页编译和渲染成功，并目视初核。第118轮覆盖300幅现行图源，本轮替换旧045图、修改266图并取得两幅当前哈希编译证据，故编译证据覆盖仍为300/300；不增加视觉终审数。详见figure-audit-round120.json。
- 实际 bash build.sh 成功，退出0，279页A4，318条书签、1723个链接。最终日志：Overfull、Missing character、undefined references、hyperref警告均0；Underfull 6处。对第47、48、124、125、126页生成渲染，目视检查第47和126页；266图文同页，045证明与图跨页且B标签附近辅助线仍可优化，不声称全书视觉终审完成。PDF SHA256 6634e01f86ae54272f9c96f6ef728b45d3c819e39305a6c286f3774cf3bfab75，PDF本地交付未推送二进制。
- GitHub Actions 对代码提交 e44268500574928edd1cdbe3e53efd26604e4206 的运行49104825001实际completed/failure，audit、build、publication-figures、figure-render均failure；audit作业151050924752、build作业151050924710日志下载均404 BlobNotFound，不能归因于TeX或本地测试。远端CI尚未通过。

## 下一轮
继续158/161等精选候选、数学漏洞、文献核验，以及136、159、210图文优化。独立数学终审、全书语义去重、文献和逐页终审尚未完成，正式出版门槛未达到。
