---
term_en: "Tilemap"
term_zh: "瓦片地图"
aliases: ["Tileset", "瓷砖地图", "图块地图"]
domain: game
category: tech
plain_zh: "把地图切成一个个同样大小的格子，每格放一块\"瓷砖\"，拼出整个关卡。"
plain_en: "A map made of equal-size grid cells, each holding one tile, so the whole level is pieced together like tiling a floor."
prompt_zh: "用瓦片地图搭关卡：格子 16×16 像素，地图 60×20 格；瓦片集包含草地、泥土、石墙、平台、尖刺，尖刺格碰到就扣血，石墙和平台格有碰撞。"
prompt_en: "Build the level with a tilemap: 16×16 px cells, a 60×20 grid. The tileset has grass, dirt, stone wall, platform and spikes. Spike tiles hurt on touch; wall and platform tiles are solid."
related: ["sprite-sheet", "procedural-generation"]
demo: demo.html
phrases_zh: ["用格子拼地图", "像拼瓷砖一样做关卡"]
phrases_en: ["grid based level", "build map from tiles"]
---
## 它是什么
关卡不用整张画，而是用一小套可重复的图块（瓦片集）在格子里拼。改关卡就像改表格，每种瓦片还能带属性，比如能不能踩、会不会扣血。

## 什么时候用
- 2D 平台跳跃、俯视角 RPG、策略游戏的地图
- 需要随机生成或快速改关卡时

## 和 Sprite Sheet 有什么区别
| | Tilemap | Sprite Sheet |
|---|---|---|
| 里面是 | 可拼接的地面、墙等小块 | 同一个东西的不同帧 |
| 用来 | 拼地图 | 做动画 |

## 常见误用
- 瓦片边缘没对齐，拼起来到处是缝。
