---
term_en: "Retention Rate"
term_zh: "留存率"
aliases: ["Retention", "次日留存", "7 日留存", "Cohort Retention"]
domain: business
category: metrics
plain_zh: "一批新用户过了一段时间后，还有多少比例在继续使用。"
plain_en: "Of a group of new users, the share still using the product after a period of time."
prompt_zh: "帮我分析过去 8 周每周新注册用户的留存：画出同期群留存表（第 1、7、30 天留存），找出留存最好和最差的两周，并推测可能的原因。"
prompt_en: "Analyze retention for users who signed up each week over the last 8 weeks: build a cohort retention table (day 1, 7 and 30), identify the best and worst weeks, and suggest likely reasons."
related: ["churn-rate", "dau-mau", "product-market-fit"]
demo: demo.html
phrases_zh: ["用户还有多少回来用", "新用户留不留得住"]
phrases_en: ["how many users come back", "do new users stick around"]
---
## 它是什么
留存率看的是**同一批用户**过了 1 天、7 天、30 天还剩多少。拉新再多，留不住就像往漏桶里倒水。留存曲线最后能"走平"而不是一路降到零，是 PMF 的重要信号。

## 什么时候用
- 判断产品是否真的被需要
- 评估新功能、新渠道带来的用户质量

## 和 Churn Rate 有什么区别
| | Retention Rate | Churn Rate |
|---|---|---|
| 看的是 | 留下来的比例 | 离开的比例 |
| 关系 | 两者相加约等于 100% | 同左 |
