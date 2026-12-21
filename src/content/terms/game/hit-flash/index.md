---
term_en: "Hit Flash"
term_zh: "受击闪白"
aliases: ["Damage Flash", "White Flash", "受伤闪烁"]
domain: game
category: game-feel
plain_zh: "角色或敌人被打中的一瞬间，整个身体闪一下白色。"
plain_en: "When a character or enemy gets hit, their whole body flashes white for an instant."
prompt_zh: "敌人被攻击命中时，把它的精灵整体变成纯白色 0.06 秒再恢复原色；如果这次攻击致命，连续闪白 3 次后再播放死亡动画。"
prompt_en: "When an enemy is hit, turn its whole sprite pure white for 0.06 seconds, then back. If the hit is fatal, flash white three times before playing the death animation."
related: ["hitstop", "screen-shake", "knockback"]
demo: demo.html
phrases_zh: ["打中时身上闪一下白", "被打到会闪"]
phrases_en: ["enemy flashes white when hit", "sprite blinks on damage"]
---
## 它是什么
受击闪白用最便宜的方式告诉玩家"**打中了**"：只要把角色画面短暂换成纯白（或纯红）。在敌人很多、画面很乱的时候，它能让玩家立刻看清是谁挨了打。

## 什么时候用
- 几乎所有动作、射击游戏
- 敌人多、特效多的场面

## 和 Hitstop 有什么区别
| | Hit Flash | Hitstop |
|---|---|---|
| 作用于 | 被打的那个角色的颜色 | 时间：画面停顿几帧 |
| 常一起用吗 | 常和顿帧、震屏叠加 | 同左 |

## 常见误用
- 闪白时间太长，看起来像贴图坏了。
