---
term_en: "Cooldown"
term_zh: "冷却时间"
aliases: ["CD", "技能冷却", "CD 时间"]
domain: game
category: mechanics
plain_zh: "技能用过一次后，要等一段时间才能再用。"
plain_en: "After using a skill, you must wait a while before using it again."
prompt_zh: "给技能栏加冷却：火球术冷却 6 秒，使用后图标变灰，并有一块从上往下顺时针转走的暗色扇形显示剩余时间，中间显示剩余秒数；冷却结束时图标闪一下。"
prompt_en: "Add cooldowns to the skill bar: Fireball has a 6-second cooldown. After casting, grey out the icon with a dark clockwise sweep showing time left and the remaining seconds in the middle; flash the icon when it is ready."
related: ["combo", "dash"]
demo: demo.html
phrases_zh: ["技能用完要等", "CD 转圈"]
phrases_en: ["wait before using skill again", "skill recharge timer"]
---
## 它是什么
冷却时间限制强力技能的使用频率，让玩家**思考什么时候用**，而不是一直按最强的那个。游戏圈常直接叫它"CD"。

## 什么时候用
- MOBA、RPG、动作游戏的技能
- 防止某个动作被无限连续使用

## 和 Combo 有什么区别
| | Cooldown | Combo |
|---|---|---|
| 限制的是 | 同一个技能多久能用一次 | 招式按什么顺序衔接 |
| 玩家要想的 | 什么时候用 | 怎么接 |

## 常见误用
- 冷却中没有任何显示，玩家不知道为什么按了没反应。
