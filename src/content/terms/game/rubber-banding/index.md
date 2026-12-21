---
term_en: "Rubber Banding"
term_zh: "橡皮筋机制"
aliases: ["Catch-up Mechanic", "动态难度追赶", "追赶机制"]
domain: game
category: mechanics
plain_zh: "落后的一方会被悄悄\"拉一把\"，领先的一方会被悄悄\"拖慢\"，让比赛一直保持接近。"
plain_en: "Players who fall behind get a quiet boost and leaders get quietly held back, keeping the race close."
prompt_zh: "给赛车游戏加橡皮筋机制：AI 赛车落后玩家超过 200 米时最高速度提高 8%，领先玩家超过 200 米时降低 8%；排名越靠后，从道具箱拿到强力道具的概率越高。"
prompt_en: "Add rubber banding to the racer: AI cars more than 200 meters behind the player get 8% more top speed, and those more than 200 meters ahead get 8% less. The further back you are, the better your odds of strong items from item boxes."
related: ["difficulty-curve"]
demo: demo.html
phrases_zh: ["落后时会被拉一把", "比赛总是很接近"]
phrases_en: ["game helps you catch up when behind", "AI slows down when ahead"]
---
## 它是什么
名字来自橡皮筋：拉得越远，往回拽的力越大。它让**比赛到最后都有悬念**，新手不会被甩得太远，但高手可能觉得领先优势被"偷走"了。

## 什么时候用
- 赛车、派对游戏
- 水平差距大的多人游戏

## 和 Difficulty Curve 有什么区别
| | Rubber Banding | Difficulty Curve |
|---|---|---|
| 调整什么 | 实时拉近差距 | 整体难度随进程怎么变 |
| 什么时候起作用 | 比赛中随时 | 整个游戏流程 |

## 常见误用
- 做得太明显，玩家发现"领先也没用"，失去努力的动力。
