---
term_en: "Variable Jump Height"
term_zh: "可变跳跃高度"
aliases: ["Short Hop", "Jump Cut", "长按跳高", "轻按跳低"]
domain: game
category: game-feel
plain_zh: "轻点跳跃键跳得低，按住不放跳得高。"
plain_en: "Tap jump for a small hop, hold it for a full jump."
prompt_zh: "让跳跃高度随按键时长变化：按住跳跃键最多 0.25 秒内持续上升，提前松开时把向上的速度立刻减半，这样轻点是小跳、长按是大跳。"
prompt_en: "Make jump height depend on how long the button is held: rising continues for up to 0.25 seconds while held, and releasing early halves the upward velocity at once, so a tap is a hop and a hold is a full jump."
related: ["double-jump", "coyote-time"]
demo: demo.html
phrases_zh: ["按得久跳得高", "轻按小跳"]
phrases_en: ["hold button to jump higher", "tap for small jump"]
---
## 它是什么
固定高度的跳跃很难控制落点。可变跳跃高度把**一个按键变成了一个可以调节的力度**，玩家能精确地跳过小坑或够到高台，这是平台游戏"手感好"的关键之一。

## 什么时候用
- 几乎所有平台跳跃游戏
- 需要精确控制落点的关卡

## 和 Double Jump 有什么区别
| | Variable Jump Height | Double Jump |
|---|---|---|
| 控制的是 | 一次跳多高 | 能不能再跳一次 |
| 操作 | 按键时长 | 空中再按一次 |
