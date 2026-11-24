# v0.114 构建、质检、贡献和独立复核

编译命令：latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error thin_pair.tex

本地实际首次编译退出0，出现两处过宽行（1.94542pt、14.73299pt）。改为陈列公式，并补充主特征积分识别后重新编译。
最终实际退出码0，PDF 3页；检查 ^!、Undefined control sequence、undefined references、multiply-defined labels、Citation/Reference undefined、Overfull、Missing character 均无匹配。三页渲染已逐页检查。源码 git hash-object 为 846bf10884b026ff28191eabc97cdbdd9e2772a1，与 GitHub blob 严格相同。PDF 与完整原始日志随本轮对话交付；未直接写入 GitHub 二进制或日志。本文件为构建记录，不冒充完整日志。
主稿仍是 v0.112；未修改其入口，未重新全量编译，不能宣称主稿与历史附卷通过。

贡献：六个命题的中文纸面证明、主/非主特征积分统一、量词及参数显式化；属于经典论证重构，不声称新数学发现。独立专家尚未受邀或给出意见；评审对象建议为解析数论和 Lean 专家。复核人待定，意见未收到，响应未发生。

交付清单：thin_pair.tex（已编译且哈希核验）；mapping-constants.md（映射、常数、文献）；assumptions.md（局部依赖及未决假设）；acceptance.md（本文件）；总台账同步更新。未满足的最终标准：全文编译、全部核心义务闭合、全工程无隐含 GRH/循环的内核验证、独立专家复核、最终完整 PDF/日志归档。
