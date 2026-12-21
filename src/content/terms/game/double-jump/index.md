---
term_en: "Double Jump"
term_zh: "二段跳"
aliases: ["Air Jump", "空中跳跃"]
domain: game
category: game-feel
plain_zh: "跳起来以后，在空中还能再跳一次。"
plain_en: "After jumping, you can jump once more while still in the air."
prompt_zh: "给角色加二段跳：在空中按跳跃键可以再起跳一次，第二跳高度是第一跳的 80%，并在脚下播放一圈小烟雾；落地后重置次数。"
prompt_en: "Add a double jump: pressing jump in mid-air jumps again at 80% of the first jump's height with a small puff of smoke under the feet. The extra jump resets on landing."
related: ["wall-jump", "variable-jump-height", "coyote-time"]
demo: demo.html
phrases_zh: ["空中再跳一下", "跳两次"]
phrases_en: ["jump again in the air", "second jump midair"]
---
## 它是什么
二段跳让玩家在空中还有**一次修正的机会**：跳早了、跳近了都能补救。很多游戏把它当作中途获得的能力，拿到后才能到达以前去不了的地方。

## 什么时候用
- 平台跳跃、银河恶魔城
- 需要给空中操作更多自由时

## 和 Wall Jump 有什么区别
| | Double Jump | Wall Jump |
|---|---|---|
| 在哪里用 | 任何空中时刻 | 贴着墙时 |
| 次数 | 通常一次，落地重置 | 只要有墙就能一直跳 |
