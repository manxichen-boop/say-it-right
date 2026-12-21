---
term_en: "Soft Lock"
term_zh: "软锁"
aliases: ["Softlock", "卡关死局", "卡死存档"]
domain: game
category: mechanics
plain_zh: "游戏没崩溃，但你被困在一个再也没办法继续推进的状态。"
plain_en: "The game hasn't crashed, but you are stuck in a state where progress is no longer possible."
prompt_zh: "检查这个解谜关卡有没有软锁：如果玩家把唯一的钥匙箱推进了角落拉不出来，就在角落处加一个可以把箱子拉回来的机关，或者提供「重置房间」按钮。"
prompt_en: "Check this puzzle level for soft locks: if the player can push the only key crate into a corner where it can never be pulled out, add a mechanism to retrieve it or a \"Reset room\" button."
related: ["checkpoint"]
demo: demo.html
phrases_zh: ["卡在一个过不去的地方", "游戏没坏但没法继续"]
phrases_en: ["stuck forever but game still runs", "cannot progress anymore"]
---
## 它是什么
软锁和死机不同：画面还在动、角色还能走，但**关键道具丢了、门永远打不开**，存档也救不回来。它通常是设计漏洞，需要在测试中专门找。

## 什么时候用
- 测试解谜、开放世界、有限资源的游戏时
- 设计不可逆操作（用掉道具、关门）时

## 和 Checkpoint 有什么区别
| | Soft Lock | Checkpoint |
|---|---|---|
| 是什么 | 一种需要避免的 bug | 一种设计手段 |
| 关系 | 存档点放在不可逆操作之前能减少软锁损失 | 同左 |
