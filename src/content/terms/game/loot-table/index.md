---
term_en: "Loot Table"
term_zh: "掉落表"
aliases: ["Drop Table", "Drop Rate", "掉落率", "爆率"]
domain: game
category: progression
plain_zh: "一张表，写着打败某个敌人或开某个箱子会掉什么、各自概率多少。"
plain_en: "A table that lists what an enemy or chest can drop and the odds of each."
prompt_zh: "给史莱姆写一张掉落表：60% 掉 1～3 金币，30% 掉小药水，9% 掉史莱姆凝胶，1% 掉稀有饰品；同一次击杀可以同时掉金币和其他物品；表用 JSON 配置方便策划调整。"
prompt_en: "Write a loot table for the slime: 60% drop 1–3 coins, 30% a small potion, 9% slime gel, 1% a rare trinket. One kill can drop coins plus another item. Keep the table in JSON so designers can tweak it."
related: ["gacha", "grinding", "procedural-generation"]
demo: demo.html
phrases_zh: ["怪物掉什么东西", "掉落概率"]
phrases_en: ["what enemies drop", "chance of getting rare items"]
---
## 它是什么
掉落表是"**打怪掉宝**"背后的那张概率清单。玩家说的"爆率"就是其中某件东西的掉落概率。调整掉落表，就能控制玩家多久能拿到好东西。

## 什么时候用
- RPG、刷宝游戏的敌人和宝箱
- 随机奖励、任务奖励

## 和 Gacha 有什么区别
| | Loot Table | Gacha |
|---|---|---|
| 是什么 | 概率清单（工具） | 收费和收集机制 |
| 玩家花的是 | 时间（打怪） | 游戏货币（常常是钱） |

## 常见误用
- 稀有物品概率太低又没有补偿，玩家刷了几十小时一无所获。
