---
term_en: "Spawn Point"
term_zh: "出生点"
aliases: ["Spawn", "Spawner", "刷怪点"]
domain: game
category: level-design
plain_zh: "玩家或敌人在地图上出现的位置。"
plain_en: "The spot on the map where players or enemies appear."
prompt_zh: "在地图上放出生点：玩家出生点 3 个，复活时选离敌人最远的那个；敌人出生点 6 个，玩家在 8 米内时不刷怪，每 20 秒刷一波。"
prompt_en: "Place spawn points: 3 for the player, respawning at the one farthest from enemies; 6 for enemies, which never spawn within 8 m of the player and come in waves every 20 seconds."
related: ["checkpoint", "aggro"]
demo: demo.html
phrases_zh: ["角色出现的地方", "怪从哪里刷出来"]
phrases_en: ["where player appears", "enemy spawn location"]
---
## 它是什么
出生点决定了战斗从哪开始。放得好，玩家有时间看清局势；放得不好，刚复活就被打死，或者怪物凭空出现在脸上。

## 什么时候用
- 多人对战的复活位置
- 敌人刷新、波次战斗

## 和 Checkpoint 有什么区别
| | Spawn Point | Checkpoint |
|---|---|---|
| 是什么 | 角色出现的位置 | 死后回来的进度点 |
| 谁用 | 玩家和敌人 | 玩家 |

## 常见误用
- 敌人出生点在玩家视线里，怪物凭空冒出来，很出戏。
