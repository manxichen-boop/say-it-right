---
term_en: "Input Latency"
term_zh: "输入延迟"
aliases: ["Input Lag", "操作延迟", "按键延迟"]
domain: game
category: game-feel
plain_zh: "从按下按键到屏幕上真的动起来，中间隔了多久。"
plain_en: "The time between pressing a button and seeing the result on screen."
prompt_zh: "检查并降低输入延迟：在每帧开始时读取输入并立刻作用到角色上，不要等下一帧；把垂直同步设为可选，并在设置里显示当前延迟（毫秒）。"
prompt_en: "Reduce input latency: read input at the start of each frame and apply it to the character immediately rather than on the next frame. Make vsync optional and show the current latency in milliseconds in settings."
related: ["input-buffering", "frame-rate", "coyote-time"]
demo: demo.html
phrases_zh: ["按了键慢半拍才动", "操作不跟手"]
phrases_en: ["controls feel delayed", "character reacts late"]
---
## 它是什么
延迟越小越跟手。超过 100 毫秒，大多数人能感觉到"慢半拍"；动作、节奏、格斗游戏对它特别敏感。

## 什么时候用
- 调手感时首先要排查的东西
- 节奏游戏、格斗游戏、平台跳跃

## 和 Input Buffering 有什么区别
| | Input Latency | Input Buffering |
|---|---|---|
| 是什么 | 一个越小越好的时间差 | 一个提前记住按键的技巧 |
| 做法 | 减少等待 | 把早按的键存起来 |

## 常见误用
- 把动作的预备动画当成延迟的借口，结果玩家每一下都觉得慢。
