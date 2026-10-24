# GitHub Actions 运行器启动前失败排查报告（2026-10-24）

## 已确认的故障位置

根据 GitHub REST API 实际记录，本仓库当前的 Actions 故障发生在作业的任何步骤运行之前，不能误报为数学测试、XeLaTeX或目录脚本执行失败。

- [构建 run 40104700169](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104700169)：discover 作业120903859524失败，runner_id=0，runner_name为空，steps=[]，约2秒即结束。后续 build 作业被跳过。
- [目录 run 40104706136](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104706136)：catalog 作业120903876385失败，runner_id=0、steps=[]，约2秒结束。
- 独立核对最近各5次 build 与 catalog，均为同类无Runner、零步骤故障。
- check-run接口显示失败的catalog作业包含2条Annotations，但当前connector禁止访问该annotations子接口。因此平台具体报错尚未取得，不能擅自断言是额度、支付还是运行器策略。
- 对照[2026-10-22成功的目录检查 run 39777045904](https://github.com/jackxiang0329-source/math_tran/actions/runs/39777045904)：当时runner_id=1000001323，有6步实际执行，并成功完成。
- 在GitHub最近100条Actions运行中均观察到failure；2026-10-22早期运行中存在成功任务。账户/仓库配置问题仍待平台界面确认。

## 源码侧实际排查

1. 变更选择器 scripts/select_changed_books.py 把本书qa下的Python文件识别为构建相关输入。
2. 图书目录包含9个已登记工程；REST目录清单与books/catalog.json的9个ID完全一致，所有项目的main.tex、README和已登记进度/质量路径存在。
3. 依据scripts/update_book_catalog.py的渲染规则，独立逐字符复算CATALOG.md：期待与实际均为11037字符且完全相等。因此当前源码没有证据支持“目录生成文件过期”这一解释。
4. 本地容器能执行第317题及第318—319题独立数学计算，但不能等同GitHub上的运行成功。
5. 构建及目录工作流的paths过滤器已修订：排除纯书籍Markdown报告更新所造成的无意义构建，仍保留TeX、测试、图形、数据、目录及新书README的必要触发。该优化无法单独解决Runner未启动。

## 后续实际处置条件

仓库管理员须打开：
- [discover失败作业](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104700169/job/120903859524)
- [catalog失败作业](https://github.com/jackxiang0329-source/math_tran/actions/runs/40104706136/job/120903876385)

查看GitHub注解的完整错误文案，并检查 Settings → Actions → General 的运行策略以及 Billing & licensing 中Actions额度和消费限制是否存在阻断。这些只是应检查的方向，不是本报告已证实的根因。

恢复后须观察到实际分配Runner、非零执行步骤和各作业最终通过，再据实核验数学回归、XeLaTeX三轮及PDF成品。尚未取得前一律标为未验收。
