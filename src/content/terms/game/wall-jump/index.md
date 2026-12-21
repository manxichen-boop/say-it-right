---
term_en: "Wall Jump"
term_zh: "蹬墙跳"
aliases: ["Wall Kick", "踢墙跳"]
domain: game
category: game-feel
plain_zh: "贴着墙时按跳，角色蹬一下墙往反方向弹出去。"
plain_en: "Press jump while touching a wall and the character kicks off it in the opposite direction."
prompt_zh: "给角色加蹬墙跳：在空中贴墙时下落速度减慢为滑墙，按跳跃向墙的反方向斜上方弹出，0.15 秒内不响应朝墙方向的输入，避免立刻贴回去。"
prompt_en: "Add wall jumping: touching a wall in mid-air slows the fall into a wall slide; pressing jump launches the character diagonally away from the wall, ignoring input toward the wall for 0.15 seconds so they do not stick right back."
related: ["double-jump", "coyote-time"]
demo: demo.html
phrases_zh: ["踩着墙往上跳", "两面墙之间来回跳"]
phrases_en: ["jump off walls", "kick off the wall to climb"]
---
## 它是什么
蹬墙跳让墙壁从障碍变成**可以借力的地方**。在两面墙之间来回蹬，就能爬上很高的竖井。通常和"滑墙"（贴墙时慢慢滑下）一起出现。

## 什么时候用
- 平台跳跃、银河恶魔城
- 需要竖向攀爬的关卡

## 和 Double Jump 有什么区别
| | Wall Jump | Double Jump |
|---|---|---|
| 需要什么 | 一面墙 | 不需要，空中就行 |
| 适合的关卡 | 竖井、窄通道 | 开阔的空中平台 |

## 常见误用
- 蹬出去的方向不受控制，玩家觉得角色被墙"弹飞"。
