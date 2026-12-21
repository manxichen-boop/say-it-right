---
term_en: "Roguelike"
term_zh: "肉鸽"
aliases: ["Roguelite", "Rogue-like", "类 Rogue"]
domain: game
category: genre
plain_zh: "每局地图随机、死了从头再来的游戏类型，每次玩都不一样。"
plain_en: "A game type with random maps each run and starting over when you die, so every run is different."
prompt_zh: "把这个动作游戏做成肉鸽结构：每局由 5 层随机生成的地牢组成，每层结束三选一获得一个强化，死亡后本局强化全部清空，但收集的灵魂可以在局外永久升级角色。"
prompt_en: "Turn this action game into a roguelike structure: each run is 5 floors of procedurally generated dungeon, pick one of three upgrades after each floor, lose all run upgrades on death, but spend collected souls on permanent upgrades between runs."
related: ["procedural-generation", "permadeath", "loot-table"]
demo: demo.html
phrases_zh: ["每局随机死了重来的游戏", "随机地牢闯关"]
phrases_en: ["random dungeon game where you restart on death", "every run is different"]
---
## 它是什么
名字来自 1980 年的老游戏《Rogue》，中文玩家谐音叫"肉鸽"。核心是**随机生成 + 永久死亡 + 每局都不一样**。现在常说的 Roguelite 是"轻度肉鸽"：死了会保留一部分局外成长。

## 什么时候用
- 想让玩家反复玩很多局的游戏
- 小团队用有限内容做出大量变化

## 和 Metroidvania 有什么区别
| | Roguelike | Metroidvania |
|---|---|---|
| 地图 | 每局随机 | 一张精心设计的大地图 |
| 死了之后 | 这一局重来 | 回到存档点继续 |

## 常见误用
- 随机性太强，一局的输赢主要靠运气而不是选择。
