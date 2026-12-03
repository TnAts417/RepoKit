# 订单取消样例

从 docs/requirement/biz/order.md 查业务依据，从 docs/test-cases/order.md 查验收用例。order.py 提供内存领域对象，test_order.py 通过 Order.cancel() 验收。

在本目录执行 python -B verify.py。仅使用 Python 标准库，实测 Python 3.10.22。退出码传递 unittest 的结果。

## 初始化取舍

依照仓库 repokit/SKILL.md 的空项目流程选用第 5、6、10 项，测试资产裁剪为领域用例。为保持样例最小，省略通用前后端规范、数据库、HTTP、Web E2E、Docker、可选技能及第 7 项的全套 Linter/CI。技术栈、内存表示、布尔返回值均为本样例的工程选择。

## 证据

evidence/red.log 和 evidence/green.log 记录同一测试入口修复前后的输出及进程退出码。evidence/order.red.txt 是红灯时实际运行的实现。要重现红灯，可将本目录复制到临时目录，在副本中用该快照替换 order.py，再执行相同命令。
