---
term_en: "Fog of War"
term_zh: "战争迷雾"
aliases: ["FoW", "迷雾", "视野"]
domain: game
category: mechanics
plain_zh: "地图上你还没去过、或者看不到的地方被一层黑雾盖住。"
plain_en: "Parts of the map you haven't explored, or can't currently see, are covered by dark fog."
prompt_zh: "给策略地图加战争迷雾：从未探索过的区域全黑，探索过但当前没有单位视野的区域变成半透明灰色，只显示地形不显示敌人；每个单位周围 5 格是清晰视野。"
prompt_en: "Add fog of war to the strategy map: never-explored areas are black; explored areas with no unit nearby turn translucent grey, showing terrain but not enemies; each unit clears a 5-tile radius of full vision."
related: ["procedural-generation"]
demo: demo.html
phrases_zh: ["没去过的地方是黑的", "地图上的黑雾"]
phrases_en: ["black areas on map you have not seen", "map hidden until explored"]
---
## 它是什么
战争迷雾制造**信息差**：你不知道敌人在哪、在干什么，所以要派人侦察、要猜。探索时一点点揭开迷雾，本身也很有乐趣。

## 什么时候用
- 即时战略、回合策略
- 探索类游戏的地图

## 和 Procedural Generation 有什么区别
| | Fog of War | Procedural Generation |
|---|---|---|
| 解决的问题 | 玩家不该看到全部信息 | 每局地图都不一样 |
| 常一起用吗 | 常一起用：随机地图 + 迷雾 = 每次都要重新探索 | 同左 |
