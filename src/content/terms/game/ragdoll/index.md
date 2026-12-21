---
term_en: "Ragdoll Physics"
term_zh: "布娃娃物理"
aliases: ["Ragdoll", "布娃娃系统"]
domain: game
category: visuals
plain_zh: "角色被打倒后不再播固定动画，而是像布娃娃一样被物理引擎甩出去、摔在地上。"
plain_en: "When a character is knocked out, physics takes over instead of a canned animation, flopping them around like a rag doll."
prompt_zh: "给敌人加布娃娃物理：生命归零时关闭动画，改由物理引擎控制头、躯干、四肢 6 个关节，按受击方向施加一次冲量，落地 3 秒后淡出。"
prompt_en: "Add ragdoll physics to enemies: when health hits zero, switch off animation and let physics drive six joints (head, torso, arms, legs). Apply one impulse in the hit direction and fade the body out 3 seconds after it lands."
related: ["knockback", "hitstop"]
demo: demo.html
phrases_zh: ["被打飞后软趴趴地摔", "死亡时身体乱甩"]
phrases_en: ["body flops when knocked out", "floppy death physics"]
---
## 它是什么
布娃娃把角色拆成几个用关节连起来的身体部件，交给物理去算。每次倒下的样子都不一样，还会撞到楼梯、桌角，显得真实又好笑。

## 什么时候用
- 敌人被击倒、角色从高处摔下
- 搞笑游戏里故意夸张的摔倒

## 和 Knockback 有什么区别
| | Ragdoll Physics | Knockback |
|---|---|---|
| 什么时候 | 倒下、失去控制以后 | 被打中、还能继续行动 |
| 谁在动 | 物理引擎控制整个身体 | 角色整体被推开一段 |

## 常见误用
- 关节没有限制，身体扭成不可能的角度。
