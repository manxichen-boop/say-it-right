---
term_en: "Spring Animation"
term_zh: "弹簧动画"
aliases: ["Spring Physics", "Spring Easing", "回弹动画"]
domain: ui
category: motion
plain_zh: "动画像挂在弹簧上一样，冲过头一点再弹回来停稳，比固定曲线更自然。"
plain_en: "Motion that behaves like it's on a spring: overshooting a little and settling back, more natural than a fixed curve."
prompt_zh: "把卡片展开动画改成弹簧动画：刚度 300、阻尼 22，展开时略微超出目标尺寸再弹回；拖拽松手后卡片按松手时的速度继续弹回原位。"
prompt_en: "Switch the card expand animation to a spring: stiffness 300, damping 22, slightly overshooting its target size and settling back. After a drag is released, the card springs home carrying the release velocity."
related: ["easing", "microinteraction"]
demo: demo.html
phrases_zh: ["弹一下再停住的动画", "Q 弹的效果"]
phrases_en: ["bouncy animation", "overshoot and settle"]
---
## 它是什么
普通缓动是一条写死的时间曲线；弹簧动画用"刚度、阻尼"两个参数模拟弹簧，所以能接住用户拖拽的速度，中途被打断也不会突兀。

## 什么时候用
- 拖拽、弹窗出现、开关切换
- 想让界面感觉"Q 弹"、有活力

## 和 Easing 有什么区别
| | Spring Animation | Easing |
|---|---|---|
| 怎么定义 | 刚度 + 阻尼 | 时长 + 曲线 |
| 被打断时 | 自然接上 | 容易跳一下 |

## 常见误用
- 阻尼太小，元素来回晃好几下才停，看着像出 bug。
