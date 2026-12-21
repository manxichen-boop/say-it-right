---
term_en: "Aggro"
term_zh: "仇恨值"
aliases: ["Threat", "Hate", "拉仇恨", "嘲讽"]
domain: game
category: mechanics
plain_zh: "敌人心里给每个玩家记一个分数，谁的分最高就追着谁打。"
plain_en: "Enemies keep a score for each player and attack whoever has the highest."
prompt_zh: "给敌人加仇恨系统：玩家造成的伤害按 1:1 增加仇恨，治疗按 0.5 增加，坦克的嘲讽技能直接把仇恨提到最高 +10%；敌人始终攻击仇恨最高的玩家，并在头顶显示它在打谁。"
prompt_en: "Add an aggro system: damage adds threat 1:1, healing adds 0.5, and the tank's taunt sets their threat to the highest +10%. Enemies always attack the player with the most threat, with an icon above their head showing the target."
related: ["telegraphing"]
demo: demo.html
phrases_zh: ["怪物会追着谁打", "坦克吸引火力"]
phrases_en: ["which player the monster attacks", "tank draws enemy attention"]
---
## 它是什么
仇恨值决定敌人**打谁**。多人游戏里，坦克负责把仇恨拉到自己身上，输出和治疗才能安全地工作，这就是"拉仇恨"的由来。

## 什么时候用
- 多人 RPG、MMO 副本
- 有队友 AI 的单人游戏

## 和 Telegraphing 有什么区别
| | Aggro | Telegraphing |
|---|---|---|
| 决定的是 | 敌人打谁 | 敌人什么时候、怎么打 |
| 给玩家的信息 | "我被盯上了" | "要躲了" |
