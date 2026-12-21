---
term_en: "Checkpoint"
term_zh: "存档点"
aliases: ["Save Point", "Respawn Point", "复活点", "检查点"]
domain: game
category: level-design
plain_zh: "关卡里的一个标记点，死了以后从这里重新开始，而不是从头来。"
plain_en: "A marker in a level: when you die, you restart from here instead of from the beginning."
prompt_zh: "在关卡中每隔一段难点放一个存档点：一面插在地上的旗子，角色经过时旗子升起并闪光，之后角色死亡会在最近一面升起的旗子处复活。"
prompt_en: "Place a checkpoint after each hard section: a flag in the ground that rises and sparkles when the player passes. After death, the player respawns at the most recent raised flag."
related: ["permadeath", "difficulty-curve"]
demo: demo.html
phrases_zh: ["死了从这里重来", "中途存档的旗子"]
phrases_en: ["respawn point after dying", "save flag in the middle of level"]
---
## 它是什么
存档点决定了**失败的代价**：存档点密，玩家敢大胆尝试；存档点稀，每次死亡都损失更多进度，紧张感更强。

## 什么时候用
- 平台跳跃、动作游戏的长关卡
- 难点之前、Boss 战门口

## 和 Permadeath 有什么区别
| | Checkpoint | Permadeath |
|---|---|---|
| 死了之后 | 从最近的点继续 | 从头开始 |
| 失败的代价 | 小 | 很大 |

## 常见误用
- 难点之后很久才有存档点，玩家每次都要重复一大段简单路程。
