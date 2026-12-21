---
term_en: "MRR"
term_zh: "月经常性收入"
aliases: ["Monthly Recurring Revenue", "ARR", "月度订阅收入"]
domain: business
category: metrics
plain_zh: "订阅业务每个月稳定会进账的钱，不算一次性的收入。"
plain_en: "The predictable money a subscription business brings in every month, excluding one-off payments."
prompt_zh: "在后台首页做一个 MRR 卡片：显示本月 MRR、比上月增长的百分比，并拆成新增、升级、降级、流失四部分，用瀑布图展示从上月到本月的变化。"
prompt_en: "Add an MRR card to the dashboard: this month's MRR, % change from last month, broken into new, expansion, contraction and churned, with a waterfall chart from last month to this month."
related: ["subscription-model", "saas", "churn-rate"]
demo: demo.html
phrases_zh: ["每月固定能收多少钱", "订阅收入"]
phrases_en: ["monthly subscription revenue", "recurring income each month"]
---
## 它是什么
MRR 把订阅收入变成一个能逐月比较的数字。它乘以 12 就是 ARR（年经常性收入）。看 MRR 的变化还要拆开看：新增了多少、流失了多少。

## 什么时候用
- SaaS、会员、订阅类产品的核心指标
- 融资时说明增长速度

## 和 Revenue 有什么区别
| | MRR | Revenue |
|---|---|---|
| 包括 | 只算持续的订阅 | 所有进账，含一次性 |
| 作用 | 预测下个月 | 记录过去 |

## 常见误用
- 把年付客户的全年费用都算进当月 MRR，数字虚高。
