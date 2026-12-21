---
term_en: Coyote Time
term_zh: 土狼时间
aliases: [Coyote Jump, 郊狼时间, 离台跳宽容]
domain: game
category: game-feel
plain_zh: 角色刚走出平台边缘的一小会儿里，按跳跃依然有效。
plain_en: For a split second after walking off a ledge, the jump button still works.
prompt_zh: 给这个 2D 平台跳跃游戏加上土狼时间：角色离开地面后的 0.1 秒内按跳跃仍然可以起跳，但如果是主动跳起离地的则不触发。
prompt_en: "Add coyote time to this 2D platformer: the player can still jump within 0.1 seconds after leaving the ground, but not if they left the ground by jumping."
related: [input-buffering]
demo: demo.html
phrases_zh: ["跑出平台还能跳", "掉下去前还能起跳"]
phrases_en: ["jump after leaving a ledge", "late jump still works"]
---

## 它是什么
玩家常常觉得"我明明按了跳"，其实那一刻角色已经走出了平台一点点。土狼时间就是在离开地面后偷偷给几帧宽容，让跳跃照样生效。玩家通常察觉不到，只会觉得手感"跟手"。名字来自动画里的郊狼：跑出悬崖后还会在空中停一下，低头看了才掉下去。

## 什么时候用
- 平台跳跃游戏，几乎是标配
- 任何"只能在地面做"的动作，比如冲刺、翻滚

## 和 Input Buffering 有什么区别
| | Coyote Time | Input Buffering |
|---|---|---|
| 宽容的方向 | 按**晚了**也算 | 按**早了**也算 |
| 典型场景 | 走出平台后才按跳 | 落地前就提前按了跳 |

两者经常一起用。

## 常见误用
- 时间给太长（超过约 0.2 秒），玩家会感觉角色在空中"踩空气"。
