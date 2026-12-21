---
term_en: "Procedural Generation"
term_zh: "程序化生成"
aliases: ["Procgen", "PCG", "随机生成"]
domain: game
category: level-design
plain_zh: "地图、关卡或道具不是人手一个个摆好的，而是电脑按规则每次自动生成。"
plain_en: "Maps, levels or items are not placed by hand but built automatically by the computer from rules, fresh each time."
prompt_zh: "用程序化生成做地牢：每层随机生成 8～12 个房间，用走廊连接并确保所有房间都能到达；入口和出口距离最远；每个房间按难度从敌人池里随机放敌人，同一个随机种子生成的地图完全一样。"
prompt_en: "Procedurally generate the dungeon: 8–12 random rooms per floor, linked by corridors so every room is reachable; entrance and exit as far apart as possible; enemies drawn from a pool by difficulty for each room. The same seed must produce the identical map."
related: ["roguelike", "fog-of-war", "loot-table"]
demo: demo.html
phrases_zh: ["每次地图都不一样", "电脑自动生成关卡"]
phrases_en: ["different map every time", "computer makes levels automatically"]
---
## 它是什么
程序化生成用**规则加随机数**造内容：同样的规则，每次掷出不同的结果。它能用很小的团队做出几乎无限的地图，但规则写不好就会生成重复、无聊或走不通的关卡。

## 什么时候用
- 肉鸽游戏的地牢
- 开放世界的地形、星球
- 随机道具和任务

## 和 Roguelike 有什么区别
| | Procedural Generation | Roguelike |
|---|---|---|
| 是什么 | 一种制作技术 | 一种游戏类型 |
| 关系 | 肉鸽游戏几乎都用它 | 依赖它让每局不同 |

## 常见误用
- 只是随机，没有设计：生成的地图每张都不一样，但每张都一样无聊。
