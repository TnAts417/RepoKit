# 领域验收

| 用例 | 操作 | 预期结果 | unittest 方法 |
|---|---|---|---|
| 首次取消 | 取消待支付订单 | 成功，状态变为已取消 | test_pending_order_changes_to_cancelled |
| 非法转换 | 取消已支付订单 | 拒绝，仍为已支付 | test_paid_order_is_rejected_and_preserved |
| 重复请求 | 对同一个待支付订单连续取消两次 | 两次均成功，第二次维持已取消 | test_retry_returns_success_without_changing_status |

执行入口为样例根目录的 verify.py。只验证单进程顺序调用；未测并发支付与取消、持久化、端到端接口或覆盖率。
