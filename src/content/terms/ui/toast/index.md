---
term_en: "Toast"
term_zh: "轻提示"
aliases: ["Snackbar", "吐司提示", "Toast Notification"]
domain: ui
category: feedback
plain_zh: "屏幕角落短暂冒出一条小消息，几秒后自己消失。"
plain_en: "A small message that pops up in a corner for a few seconds, then disappears on its own."
prompt_zh: "用户点击「保存」后，在屏幕底部中间弹出一条深色轻提示「已保存 ✓」，3 秒后自动淡出，不需要用户点击。"
prompt_en: "After the user clicks \"Save\", show a dark toast saying \"Saved ✓\" at the bottom center of the screen that fades out automatically after 3 seconds, with no click required."
related: ["modal", "alert-banner"]
demo: demo.html
phrases_zh: ["角落冒出来又消失的提示", "保存成功的小提示"]
phrases_en: ["little message that disappears", "saved notification popup"]
---

## 它是什么
Toast 的名字来自烤面包机：面包"叮"一下弹出来。它只负责告诉用户"发生了什么"，不要求用户做任何事。

## 什么时候用
- 保存成功、复制成功、已发送
- 不严重、不需要用户处理的提醒

## 和 Modal 有什么区别
| | Toast | Modal |
|---|---|---|
| 需要用户操作吗 | 不需要，会自己消失 | 需要 |
| 会挡住页面吗 | 不会 | 会 |

## 常见误用
- 把错误信息或重要信息放进 Toast，用户可能根本没看到它就消失了。
