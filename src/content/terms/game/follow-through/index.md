---
term_en: "Follow-Through"
term_zh: "跟随动作"
aliases: ["Overshoot", "收招", "惯性余动"]
domain: game
category: game-feel
plain_zh: "动作做完后身体和挂件不会马上停，而是顺着惯性再晃一下才停稳。"
plain_en: "After a move ends, the body and anything hanging off it keep going a little with momentum before settling."
prompt_zh: "给角色加跟随动作：急停时身体往前多冲 6 像素再弹回，头发和披风比身体晚 0.1 秒停下，并来回晃两下。"
prompt_en: "Add follow-through: when the character stops suddenly, overshoot 6 pixels forward and spring back; hair and cape stop 0.1 seconds later than the body and swing twice before settling."
related: ["anticipation", "squash-and-stretch", "easing"]
demo: demo.html
phrases_zh: ["停下来还会晃一下", "披风头发跟着甩"]
phrases_en: ["hair keeps swinging after stopping", "overshoot then settle"]
---
## 它是什么
真实的东西有重量，不会说停就停。让主体先停、挂件后停，再加一点回弹，动作就显得有分量、不僵硬。

## 什么时候用
- 角色急停、落地、挥砍收尾
- 头发、披风、尾巴这类挂件

## 和 Anticipation 有什么区别
| | Follow-Through | Anticipation |
|---|---|---|
| 出现在 | 动作之后 | 动作之前 |
| 看起来 | 惯性、重量 | 蓄力、预告 |

## 常见误用
- 晃得太久，角色停下来半天还在抖，看着像果冻。
