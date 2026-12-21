---
term_en: "Microinteraction"
term_zh: "微交互"
aliases: ["Micro-interaction", "Micro Animation", "细节动效"]
domain: ui
category: motion
plain_zh: "点赞、开关、按按钮时那一下小小的动画反馈，让操作有\"回应\"。"
plain_en: "The tiny animated response when you like, toggle or press something, so the action feels acknowledged."
prompt_zh: "给点赞按钮加微交互：点击时爱心先缩小到 0.8 再弹到 1.2 后回到 1，同时变成红色，周围迸出几个小圆点，数字 +1 向上翻动；取消点赞时直接变回灰色。"
prompt_en: "Add a microinteraction to the like button: on click the heart shrinks to 0.8, pops to 1.2 and settles at 1 while turning red, a few small dots burst around it, and the count flips up by one. Unliking just turns it grey again."
related: ["toggle-switch", "easing"]
demo: demo.html
phrases_zh: ["点赞时的小动画", "按钮按下去的反馈"]
phrases_en: ["little animation when you click like", "button feedback animation"]
---
## 它是什么
微交互是**围绕一个小动作的完整反馈**：触发（点击）、反馈（动画、声音、震动）、结果（状态改变）。它让用户确定"我点到了，而且成功了"。

## 什么时候用
- 点赞、收藏、关注
- 开关、复选框
- 复制成功、下拉刷新

## 和 Easing 有什么区别
| | Microinteraction | Easing |
|---|---|---|
| 是什么 | 一个完整的小反馈设计 | 动画快慢变化的曲线 |
| 关系 | 好的微交互离不开合适的缓动 | 微交互的组成部分之一 |

## 常见误用
- 每天要按上百次的按钮也加长动画，用户会觉得慢。
