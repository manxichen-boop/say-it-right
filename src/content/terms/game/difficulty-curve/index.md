---
term_en: "Difficulty Curve"
term_zh: "难度曲线"
aliases: ["Difficulty Ramp", "Pacing", "难度节奏"]
domain: game
category: level-design
plain_zh: "游戏从头到尾难度怎么变化：哪里简单、哪里突然变难、哪里让你喘口气。"
plain_en: "How a game's difficulty changes from start to finish: where it is easy, where it spikes, and where it lets you breathe."
prompt_zh: "重新安排这 10 个关卡的难度曲线：整体逐步上升，每 3 关出现一个难度高峰（新敌人或 Boss），高峰之后紧接一个较轻松的关卡让玩家喘口气；第 1 关只教一个操作。"
prompt_en: "Rework the difficulty curve across these 10 levels: an overall gradual rise, a spike every third level (a new enemy or a boss), followed right away by an easier level to breathe; level 1 teaches just one action."
related: ["rubber-banding", "checkpoint"]
demo: demo.html
phrases_zh: ["越玩越难的节奏", "难度一下子太高"]
phrases_en: ["game gets harder over time", "sudden difficulty spike"]
---
## 它是什么
难度曲线是把整个游戏的难度画成一条线。好的曲线**不是一直往上**，而是升高、喘口气、再升高，像爬楼梯中间有平台。突然的"难度墙"是玩家放弃的常见原因。

## 什么时候用
- 规划关卡顺序时
- 玩家在某一关大量流失时

## 和 Rubber Banding 有什么区别
| | Difficulty Curve | Rubber Banding |
|---|---|---|
| 调整方式 | 设计好的，整个流程 | 实时，根据玩家表现 |
| 作用范围 | 整个游戏 | 一局比赛 |

## 常见误用
- 开头就放最难的部分，新手还没学会就被劝退。
