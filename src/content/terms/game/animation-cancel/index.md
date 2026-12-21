---
term_en: "Animation Cancel"
term_zh: "动作取消"
aliases: ["Cancel Window", "取消", "技能取消"]
domain: game
category: game-feel
plain_zh: "一个动作还没播完，就允许用另一个动作（比如闪避）把它打断。"
plain_en: "Letting the player cut an animation short by starting another action, such as a dodge, before it finishes."
prompt_zh: "给攻击加动作取消：挥刀动画的后 40% 可以被闪避或下一次攻击打断，前 60% 不能取消；可取消的那段时间角色身上闪一下白边提示。"
prompt_en: "Add animation cancelling to attacks: the last 40% of the swing animation can be interrupted by a dodge or the next attack, the first 60% cannot. Flash a thin white outline on the character while the cancel window is open."
related: ["combo", "input-buffering", "dodge-roll"]
demo: demo.html
phrases_zh: ["动作没做完就能接下一个", "打一半能马上闪开"]
phrases_en: ["interrupt attack with dodge", "cut animation short"]
---
## 它是什么
每个动作都有"出手前、出手、收招"几段。动作取消就是规定哪一段可以被别的动作打断。能取消，操作就跟手；什么都不能取消，角色就像被动画绑住。

## 什么时候用
- 动作游戏里攻击接闪避
- 格斗游戏里普通技接必杀技
- 想让高手打出更快节奏的时候

## 和 Input Buffering 有什么区别
| | Animation Cancel | Input Buffering |
|---|---|---|
| 解决什么 | 动作太长、被绑住 | 按早了按键被吞掉 |
| 玩家感觉 | 我能随时变招 | 我按的都算数 |

## 常见误用
- 整个动作都能取消，出招就没有代价，战斗失去取舍。
