---
term_en: "HUD"
term_zh: "HUD 抬头显示"
aliases: ["Heads-Up Display", "游戏界面", "状态栏"]
domain: game
category: visuals
plain_zh: "叠在游戏画面上的血条、弹药、小地图、分数这些信息。"
plain_en: "The health bar, ammo, minimap and score shown on top of the game view."
prompt_zh: "设计战斗 HUD：左上角血条和体力条，右下角弹药数，右上角小地图；受伤时血条抖动并闪红，满血 5 秒后血条自动变半透明。"
prompt_en: "Design a combat HUD: health and stamina bars top left, ammo count bottom right, minimap top right. When hurt, the health bar shakes and flashes red; after 5 seconds at full health it fades to semi-transparent."
related: ["fog-of-war", "hit-flash"]
demo: demo.html
phrases_zh: ["屏幕上的血条和分数", "游戏画面角落的信息"]
phrases_en: ["health bar on screen", "game ui overlay"]
---
## 它是什么
HUD 原本是战斗机飞行员不用低头就能看到的仪表。在游戏里，它是玩家一边玩一边要瞄一眼的东西：还剩多少血、多少子弹、往哪走。

## 什么时候用
- 动作、射击、赛车等需要随时看状态的游戏
- 设计时先问：这个信息玩家要随时看吗？

## 和 Menu 有什么区别
| | HUD | Menu |
|---|---|---|
| 什么时候出现 | 玩的时候一直在 | 暂停后才打开 |
| 放什么 | 血量、弹药这类即时信息 | 设置、装备、存档 |

## 常见误用
- 把所有信息都堆在 HUD 上，画面中间都快看不见了。
