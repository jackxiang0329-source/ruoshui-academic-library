# 原书矢量图资源（构建时还原）

本目录将 250 幅原书矢量图压缩为 `figures.tar.gz`，按 1 MiB 切分成 17 个二进制分段（Git blob），以避免将 250 个高体积 PDF 文件重复加入 Git 历史。**这些是插图素材，不是整书 PDF。**

原始归档 SHA-256：`0329d9e076cca26e56a270eb033c9a3f63e22ebc3b35432b1bb8757dc3d9cb18`

GitHub Actions 会在编译之前执行 `bash restore_figures.sh`，还原 `figures/` 下的 250 幅矢量 PDF。无需自行下载或手动解包。源码在 `chapters/` 中，可以独立编辑。除本书插图源素材外，请勿向仓库提交原版完整 PDF。

仅供对照、排版、校订使用；原著及原始插图版权归各自权利人所有。
