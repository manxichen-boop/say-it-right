---
term_en: "DAU / MAU"
term_zh: "日活 / 月活"
aliases: ["DAU", "MAU", "Daily Active Users", "Monthly Active Users", "日活跃用户", "月活跃用户"]
domain: business
category: metrics
plain_zh: "每天 / 每月有多少不同的人真正打开并使用了你的产品。"
plain_en: "How many different people actually open and use your product each day or month."
prompt_zh: "帮我定义我们 App 的「活跃用户」：用户做了哪些行为才算活跃（不只是打开），并写出计算 DAU、MAU 和 DAU/MAU 比值的 SQL，说明这个比值多少算健康。"
prompt_en: "Help me define an \"active user\" for our app (more than just opening it), write SQL to calculate DAU, MAU and the DAU/MAU ratio, and explain what ratio counts as healthy."
related: ["retention-rate", "north-star-metric"]
demo: demo.html
phrases_zh: ["每天有多少人在用", "用户活跃度"]
phrases_en: ["how many people use the app daily", "active user count"]
---
## 它是什么
DAU 是日活跃用户数，MAU 是月活跃用户数。两者相除（DAU/MAU）叫**粘性**：比值越高，说明用户越是天天都来。关键在于先定义清楚"活跃"是什么行为。

## 什么时候用
- 衡量产品规模和健康度
- 向投资人汇报

## 和 Retention Rate 有什么区别
| | DAU / MAU | Retention Rate |
|---|---|---|
| 回答的问题 | 现在有多少人在用 | 新来的人有多少留下来 |
| 看的是 | 某一天或某个月的总量 | 同一批用户随时间的变化 |

## 常见误用
- 把打开 App 就算活跃，推送一发数字就好看，但没有意义。
