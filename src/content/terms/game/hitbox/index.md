---
term_en: "Hitbox"
term_zh: "判定框"
aliases: ["Hurtbox", "Collision Box", "碰撞箱", "受击框"]
domain: game
category: mechanics
plain_zh: "游戏里看不见的方框，用来判断攻击到底有没有打中。"
plain_en: "An invisible box the game uses to decide whether an attack actually hit."
prompt_zh: "给角色加判定框：受击框比角色贴图小 20%，攻击判定框只在挥剑动画的第 5 到第 9 帧出现；按 F1 时把所有判定框用半透明红色和绿色显示出来方便调试。"
prompt_en: "Add hitboxes to the character: the hurtbox is 20% smaller than the sprite, and the attack hitbox only exists on frames 5 to 9 of the sword swing. Pressing F1 shows all boxes as translucent red and green for debugging."
related: ["i-frames"]
demo: demo.html
phrases_zh: ["判断有没有打中的框", "明明没碰到却受伤"]
phrases_en: ["box that decides if you got hit", "got hit without touching"]
---

## 它是什么
游戏不会逐个像素比较角色形状，而是用简单的方框或圆形来算碰撞。严格地说，攻击方的框叫 Hitbox，被打的框叫 Hurtbox。判定框比贴图小，玩家会觉得"擦着没事"，体验更友好。

## 什么时候用
- 所有有攻击、碰撞、拾取的游戏
- 玩家抱怨"明明没碰到却死了"时，先查判定框

## 和 I-frames 有什么区别
| | Hitbox | I-frames |
|---|---|---|
| 是什么 | 一块区域 | 一段时间 |
| 作用 | 决定打没打中 | 这段时间内打中也不算 |
