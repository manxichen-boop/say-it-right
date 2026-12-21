---
term_en: "Alert Banner"
term_zh: "警告横幅"
aliases: ["Banner", "Notice Bar", "通知条", "顶部横幅"]
domain: ui
category: feedback
plain_zh: "页面顶部横跨整行的一条提示，一直在那里，直到问题解决或你关掉它。"
plain_en: "A strip across the top of the page with a message that stays until the issue is fixed or you close it."
prompt_zh: "当用户的会员 3 天后到期时，在页面最顶部显示一条横跨整宽的黄色警告横幅：「你的会员将在 3 天后到期」，右侧有「立即续费」链接和关闭 × 按钮。"
prompt_en: "When the user's membership expires in 3 days, show a full-width yellow alert banner at the very top: \"Your membership expires in 3 days\", with a \"Renew now\" link and a close × on the right."
related: ["toast", "modal"]
demo: demo.html
phrases_zh: ["顶部一直挂着的提示条", "网站上方的通知横条"]
phrases_en: ["message bar across the top", "warning strip on website"]
---
## 它是什么
警告横幅用来说**比较重要、但不必打断用户**的事情：会员要到期、系统维护、网络断开。它不会自己消失，用户看完可以关掉。

## 什么时候用
- 账号或付款问题
- 即将进行的维护通知
- 离线、同步失败等持续状态

## 和 Toast 有什么区别
| | Alert Banner | Toast |
|---|---|---|
| 会自己消失吗 | 不会 | 几秒后消失 |
| 位置 | 页面顶部，横跨整行 | 角落的小块 |
| 适合 | 需要留意、持续存在的事 | 一次性的小反馈 |

## 常见误用
- 同时挂好几条横幅，把正文挤到屏幕下面去。
