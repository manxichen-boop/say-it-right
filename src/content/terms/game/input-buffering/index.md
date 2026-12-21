---
term_en: "Input Buffering"
term_zh: "输入缓冲"
aliases: ["Jump Buffer", "Buffered Input", "预输入"]
domain: game
category: game-feel
plain_zh: "按键按早了一点也不浪费，游戏会先记住，等到能做的那一刻自动执行。"
plain_en: "If you press a button a little too early, the game remembers it and performs the action the moment it becomes possible."
prompt_zh: "给角色的跳跃加上输入缓冲：在落地前 0.15 秒内按下跳跃键会被记住，角色一落地就自动起跳。"
prompt_en: "Add input buffering to jumping: a jump pressed within 0.15 seconds before landing is remembered, and the character jumps automatically the instant it touches the ground."
related: ["coyote-time"]
demo: demo.html
phrases_zh: ["按早了也能触发", "落地前按跳也算"]
phrases_en: ["pressing too early still works", "jump pressed before landing"]
---

## 它是什么
人的反应总有误差。没有输入缓冲时，玩家落地前一瞬按了跳却没反应，会觉得游戏"吞键"。格斗游戏里的连招也大量依赖它。

## 什么时候用
- 平台跳跃：落地前按跳
- 格斗、动作游戏：上一招没结束就输入下一招

## 和 Coyote Time 有什么区别
| | Input Buffering | Coyote Time |
|---|---|---|
| 宽容的方向 | 按早了也算 | 按晚了也算 |
| 典型场景 | 还没落地就按跳 | 已经走出平台才按跳 |
