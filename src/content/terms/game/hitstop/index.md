---
term_en: "Hitstop"
term_zh: "顿帧"
aliases: ["Hit Pause", "Hitlag", "Freeze Frame", "卡肉"]
domain: game
category: game-feel
plain_zh: "攻击打中的一瞬间，画面停顿几帧，让打击感更\"重\"。"
plain_en: "When an attack lands, the game freezes for a few frames so the hit feels heavier."
prompt_zh: "给近战攻击加顿帧：命中敌人时攻击者和敌人一起暂停 0.08 秒，重攻击暂停 0.15 秒，其他物体正常运动。"
prompt_en: "Add hitstop to melee attacks: when a hit lands, freeze both the attacker and the enemy for 0.08 seconds (0.15 seconds for heavy attacks) while everything else keeps moving."
related: ["screen-shake", "hit-flash"]
demo: demo.html
phrases_zh: ["打中时画面卡一下", "打击感 卡肉"]
phrases_en: ["game freezes when you hit", "heavy hit feeling"]
---

## 它是什么
现实中打到硬东西时会有短暂的"阻力"。顿帧模拟了这种阻力，玩家会觉得这一下真的打中了，中文玩家常说的"卡肉感"就是它。

## 什么时候用
- 动作游戏、格斗游戏的攻击命中
- 暴击、击杀等需要强调的瞬间

## 和 Screen Shake 有什么区别
| | Hitstop | Screen Shake |
|---|---|---|
| 做了什么 | 时间停顿几帧 | 镜头抖动 |
| 强调的是 | 力量感、"打中了" | 冲击、爆炸的震动 |

## 常见误用
- 每一下都停太久，节奏会变得拖沓。
