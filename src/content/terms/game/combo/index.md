---
term_en: "Combo"
term_zh: "连招"
aliases: ["Combo Chain", "连击", "Combo System"]
domain: game
category: mechanics
plain_zh: "按一定顺序和节奏连续出招，招式能连成一串，伤害和观赏性都更高。"
plain_en: "Pressing attacks in the right order and rhythm chains them into a string that hits harder and looks cooler."
prompt_zh: "做一个三段连招：连续按攻击键分别打出横砍、上挑、重劈，两次按键间隔必须在 0.5 秒内，否则回到第一段；屏幕右侧显示连击数，第三段触发顿帧和震屏。"
prompt_en: "Build a three-hit combo: pressing attack repeatedly does a slash, an uppercut, then a heavy slam. Each press must come within 0.5 seconds of the last or the chain resets. Show a hit counter on the right; the third hit triggers hitstop and screen shake."
related: ["input-buffering", "hitstop", "cooldown"]
demo: demo.html
phrases_zh: ["连续出招", "一套连续技"]
phrases_en: ["chain attacks together", "string of hits"]
---
## 它是什么
连招让简单的按键变成**有节奏的表演**：按对顺序和时机，招式会衔接得更流畅、伤害更高。连击数显示则直接奖励玩家打得漂亮。

## 什么时候用
- 格斗游戏、动作游戏
- 想让战斗有学习深度时

## 和 Input Buffering 有什么区别
| | Combo | Input Buffering |
|---|---|---|
| 是什么 | 玩法：一串招式 | 手感技巧：提前按也算数 |
| 关系 | 好的连招需要输入缓冲才顺手 | 服务于连招等操作 |

## 常见误用
- 连招要求太严格，普通玩家永远打不出来。
