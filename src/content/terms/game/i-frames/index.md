---
term_en: "I-frames"
term_zh: "无敌帧"
aliases: ["Invincibility Frames", "Invulnerability Frames", "无敌时间"]
domain: game
category: mechanics
plain_zh: "翻滚、闪避或者刚受伤后的一小段时间里，角色不会受到伤害。"
plain_en: "For a brief moment during a dodge or right after taking damage, the character can't be hurt."
prompt_zh: "给翻滚动作加无敌帧：翻滚开始后的第 3 到第 15 帧角色不受伤害；另外受伤后有 1 秒无敌时间，期间角色闪烁。"
prompt_en: "Add i-frames to the dodge roll: the character is invulnerable from frame 3 to frame 15 of the roll. Also give 1 second of invulnerability after taking damage, during which the character blinks."
related: ["hitbox", "dodge-roll"]
demo: demo.html
phrases_zh: ["翻滚时不会受伤", "闪避无敌"]
phrases_en: ["cannot be hurt while dodging", "invincible during roll"]
---

## 它是什么
i 是 invincibility（无敌）的缩写。它让闪避真正"有用"，也防止玩家在一瞬间被连续伤害秒杀。

## 什么时候用
- 动作游戏里的翻滚、闪避
- 受伤后的保护时间

## 和 Hitbox 有什么区别
| | I-frames | Hitbox |
|---|---|---|
| 是什么 | 一段时间 | 一块区域 |
| 作用 | 这段时间内不会被打中 | 决定"打没打中"的判定范围 |
