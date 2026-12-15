# 嵌套工作流归档索引

旧子项目的 `.github/workflows/` 在合并仓库中不是 GitHub Actions 自动执行入口。本批将电工电子、解析几何、线性代数三份旧配置原样归档，保留完整 Git blob、原路径映射和历史；原始历史快照及尚未处理的子项目暂保留，后续逐项核对引用。恢复专项 CI 时须适配根路径、验证触发条件及实际运行结果。本批不改动任何现有根工作流。

整理前提交：`06f8f3952f2d307719eec6f577a9a9fd3da9d368`。

| 原路径 | 归档文件 | 原始 Git blob SHA |
|---|---|---|
| `engineering/electrical-electronics/.github/workflows/latex.yml` | [engineering/electrical-electronics/latex.yml](engineering/electrical-electronics/latex.yml) | `a9ebdf5cedeef90119971fce896b8df032d676ac` |
| `mathematics/analytic-geometry/.github/workflows/elegantbook-check.yml` | [mathematics/analytic-geometry/elegantbook-check.yml](mathematics/analytic-geometry/elegantbook-check.yml) | `cc8982402932e90c968b3e5e6499016875754b72` |
| `mathematics/linear-algebra/.github/workflows/books.yml` | [mathematics/linear-algebra/books.yml](mathematics/linear-algebra/books.yml) | `a7c86f0f6da2b8911d7da0bcb4ca0c3e558ebf81` |

## 数学讲义与笔记

整理前提交：`42002a4871bf7928ecfc1108f81308d904b1dd13`。以下 12 份历史配置原样迁移，不作为根工作流启用。

| 原路径 | 归档文件 | 原始 Git blob SHA |
|---|---|---|
| `mathematics/lecture-notes/.github/workflows/abc-equivalents-build.yml` | [abc-equivalents-build.yml](mathematics/lecture-notes/abc-equivalents-build.yml) | `4b1f6a2d98ac160e49e123d5c2a167cabbc1043e` |
| `mathematics/lecture-notes/.github/workflows/abc-runner-probe.yml` | [abc-runner-probe.yml](mathematics/lecture-notes/abc-runner-probe.yml) | `efee196555e3bde44702439fca717bf1e151c93d` |
| `mathematics/lecture-notes/.github/workflows/beautiful-integrals.yml` | [beautiful-integrals.yml](mathematics/lecture-notes/beautiful-integrals.yml) | `48ac8693868ab456e45afbc286faab557693f22c` |
| `mathematics/lecture-notes/.github/workflows/beautiful-plane-geometry.yml` | [beautiful-plane-geometry.yml](mathematics/lecture-notes/beautiful-plane-geometry.yml) | `3c4a9f839be9fdd85af0f9fb67c95767551d3db3` |
| `mathematics/lecture-notes/.github/workflows/century-pure-mathematics.yml` | [century-pure-mathematics.yml](mathematics/lecture-notes/century-pure-mathematics.yml) | `047c1531cb6772fd7238e445cb4d881b1c814feb` |
| `mathematics/lecture-notes/.github/workflows/chen-theorem.yml` | [chen-theorem.yml](mathematics/lecture-notes/chen-theorem.yml) | `98c435d141aa0fa483fc7b45fdc6b4090da17f2a` |
| `mathematics/lecture-notes/.github/workflows/gaoshu-upper-final-500.yml` | [gaoshu-upper-final-500.yml](mathematics/lecture-notes/gaoshu-upper-final-500.yml) | `301db6077af1246bf85d144d4cd46f7eb3f00032` |
| `mathematics/lecture-notes/.github/workflows/goldbach-build.yml` | [goldbach-build.yml](mathematics/lecture-notes/goldbach-build.yml) | `aed2df93586de81250e96ff10047ca4cf1db2ebe` |
| `mathematics/lecture-notes/.github/workflows/grh-500p.yml` | [grh-500p.yml](mathematics/lecture-notes/grh-500p.yml) | `e5a7effc2ee11ee2448e294b81bbbbd4af9265d7` |
| `mathematics/lecture-notes/.github/workflows/grh-closure-tex.yml` | [grh-closure-tex.yml](mathematics/lecture-notes/grh-closure-tex.yml) | `f0da3d61f5ba263b3e1552c726d3f1a4f8918b5e` |
| `mathematics/lecture-notes/.github/workflows/rh-equivalents-build.yml` | [rh-equivalents-build.yml](mathematics/lecture-notes/rh-equivalents-build.yml) | `53f9a486b51e9c70b095d9f820c7b4731861c09d` |
| `mathematics/lecture-notes/.github/workflows/tongji-linear-algebra-tikz.yml` | [tongji-linear-algebra-tikz.yml](mathematics/lecture-notes/tongji-linear-algebra-tikz.yml) | `13814d1acf5a8082d6144b4fcc8e1d865b8ddd94` |
