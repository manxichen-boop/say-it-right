---
term_en: "Easing"
term_zh: "缓动曲线"
aliases: ["Easing Curve", "Easing Function", "Timing Function", "缓动函数", "ease-out"]
domain: ui
category: motion
plain_zh: "动画在开头和结尾快慢的变化方式，决定它看起来\"顺不顺\"。"
plain_en: "How an animation speeds up and slows down along the way; it decides whether motion feels natural."
prompt_zh: "把所有弹出层的出现动画改成 ease-out 缓动，曲线用 cubic-bezier(0.23, 1, 0.32, 1)，时长 200ms：开始很快，快到终点时柔和地减速停下。"
prompt_en: "Change every popup's entrance animation to an ease-out curve, cubic-bezier(0.23, 1, 0.32, 1), lasting 200ms: fast at the start, gently slowing down as it arrives."
related: ["microinteraction", "spring-animation"]
demo: demo.html
phrases_zh: ["动画开头快结尾慢", "让动画更自然顺滑"]
phrases_en: ["animation speed curve", "make motion feel smooth not robotic"]
---
## 它是什么
现实里的东西不会匀速起步、匀速刹车。缓动曲线控制动画**每个时刻走多快**：ease-out 先快后慢，适合东西出现；ease-in-out 两头慢中间快，适合在屏幕上移动；linear 匀速，只适合一直转的转圈和跑马灯。

## 什么时候用
- 所有界面动画都要选一条
- 弹窗、菜单出现用 ease-out
- 进度条、跑马灯用 linear

## 和 Spring Animation（弹簧动画） 有什么区别
| | Easing | Spring Animation |
|---|---|---|
| 怎么定义 | 一条固定时长的曲线 | 弹性、阻尼等物理参数 |
| 能被打断吗 | 打断时容易生硬 | 可以自然地接着动 |

## 常见误用
- 界面元素出现时用 ease-in（先慢后快），用户点了之后要等一下才看到动静，显得卡。
