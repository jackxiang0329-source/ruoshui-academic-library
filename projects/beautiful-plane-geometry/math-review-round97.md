# 第九十七轮：八幅缺证图源编译与验收台账自动化

基线 54db5a18b56d51b164b0e5fff1571ef35e3b6cd9。本地 git ls-remote 仍因 github.com 无法解析而失败；GitHub connector 可读取源文件。第96轮 Actions 49074216697 四作业均失败，步骤字段为空、无产物，根因仍未知，未擅改CI。此次未完整检出、未整书编译。

从第96轮缺编译清单选8幅，通过 connector 读取并在容器重建源文件，逐项 git hash-object 与仓库核对，使用与 audit_figures.py 相同的 standalone wrapper；XeLaTeX、pdfinfo、pdftoppm 1200像素渲染均通过，最终日志未检出 Warning、Overfull 或 Missing character。联系表目视检查；anticenter 的 O/G/S 标签距离过近，调整引线和标签位置后重新编译及查看单图；几何坐标未改。最终八幅记录见 figure-audit-round97.json。

继承第96轮台账时重新核对每一条证据的图源blob和共享样式blob；补入8幅当前实测证据。{"historical_manifests":26,"matching_historical_records":146,"historical_unique_compiled":145,"historical_unique_visual_records":83,"current_compiled_evidence":156,"current_visual_evidence":94,"missing_compiled_evidence":144,"missing_visual_evidence":206,"round97_new_compiled":8,"round97_new_visual_records":8}。新增 audit_publication_evidence.py 可扫描全部结构化清单、匹配版本、去重及输出缺口；在8图局部目录实际执行，另以合成样本8项断言检查重复记录、失效样式、未知图源、失败状态与视觉标记，--require-all 拒绝仅8幅的局部目录。完整目录脚本执行仍待检出，本轮台账为远程版本核对与增量合并，不冒充本地全量重算。视觉记录不是独立数学终审。未改数学正文、未全量渲染或逐页排版、未完成文献终审。
