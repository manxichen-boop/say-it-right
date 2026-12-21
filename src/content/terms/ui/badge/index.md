---
term_en: "Badge"
term_zh: "徽标"
aliases: ["Notification Badge", "小红点", "角标", "Dot"]
domain: ui
category: feedback
plain_zh: "图标右上角的小红点或小数字，提醒你有新消息。"
plain_en: "A small red dot or number on the corner of an icon, telling you something new is waiting."
prompt_zh: "在顶栏的铃铛图标右上角加一个红色圆形徽标，显示未读通知数量；超过 99 显示「99+」，没有未读时徽标隐藏；点开通知后数字清零。"
prompt_en: "Add a red circular badge to the top-right of the bell icon showing the unread count. Show \"99+\" above 99, hide it at zero, and clear it once the notifications are opened."
related: ["toast", "tooltip"]
demo: demo.html
phrases_zh: ["图标上的小红点", "右上角的数字"]
phrases_en: ["red dot on icon", "number on app icon"]
---
## 它是什么
徽标是贴在图标或头像角上的**小红点或数字**。它不解释发生了什么，只提醒"这里有新东西"，引导用户点进去看。

## 什么时候用
- 未读消息、通知数量
- 购物车里的商品数
- "新功能"小标签

## 和 Toast 有什么区别
| | Badge | Toast |
|---|---|---|
| 在哪里 | 贴在某个图标上，一直在 | 屏幕角落，几秒后消失 |
| 告诉用户 | 有多少新东西 | 刚刚发生了什么 |

## 常见误用
- 到处都是小红点，用户很快就不再理会它们。
