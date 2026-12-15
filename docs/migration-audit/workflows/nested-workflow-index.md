# 嵌套工作流归档索引

旧子项目的 `.github/workflows/` 在合并仓库中不是 GitHub Actions 自动执行入口。本批将电工电子、解析几何、线性代数三份旧配置原样归档，保留完整 Git blob、原路径映射和历史；其他子项目及原始历史快照暂保留，后续逐项核对引用。恢复专项 CI 时须适配根路径、验证触发条件及实际运行结果。本批不改动任何现有根工作流。

整理前提交：`06f8f3952f2d307719eec6f577a9a9fd3da9d368`。

| 原路径 | 归档文件 | 原始 Git blob SHA |
|---|---|---|
| `engineering/electrical-electronics/.github/workflows/latex.yml` | [engineering/electrical-electronics/latex.yml](engineering/electrical-electronics/latex.yml) | `a9ebdf5cedeef90119971fce896b8df032d676ac` |
| `mathematics/analytic-geometry/.github/workflows/elegantbook-check.yml` | [mathematics/analytic-geometry/elegantbook-check.yml](mathematics/analytic-geometry/elegantbook-check.yml) | `cc8982402932e90c968b3e5e6499016875754b72` |
| `mathematics/linear-algebra/.github/workflows/books.yml` | [mathematics/linear-algebra/books.yml](mathematics/linear-algebra/books.yml) | `a7c86f0f6da2b8911d7da0bcb4ca0c3e558ebf81` |
