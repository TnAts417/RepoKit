# RepoKit

RepoKit 是一个由三份 Markdown 组成的 Codex skill，帮团队把工程约定、需求和验证命令写进仓库。下一次 agent 接手任务时，可以从 `AGENTS.md` 找到业务依据，知道改完该跑哪些测试。

## 怎么用

把本仓库的 [repokit](repokit/) 目录复制到目标项目的 `.agents/skills/repokit/`，在该项目中打开 Codex，输入：

> 用 $repokit 检查这个项目，补齐需求文档、测试入口和 AGENTS.md。已有约定继续沿用。

RepoKit 会先检查项目现状，列出建议补齐的内容，再按你选定的范围执行。

## 例子：只有待支付订单才能取消

待支付订单取消成功，已支付订单取消失败。那同一笔订单取消成功后再点一次呢？RepoKit 引导 agent 先查已有约定；如果不同答案会改变测试结果，而且项目里找不到依据，再问需求方。

在[订单样例](samples/order-cancel/)中，需求文档已约定“重复取消返回成功”。对应测试对同一笔订单连续取消两次，检查第二次仍返回成功，订单状态仍为已取消。

在 RepoKit 仓库根目录用 Python 3 运行全部三个用例：

```sh
python -B samples/order-cancel/verify.py
```
