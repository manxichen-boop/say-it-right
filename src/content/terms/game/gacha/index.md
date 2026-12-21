---
term_en: "Gacha"
term_zh: "抽卡"
aliases: ["Gacha Mechanic", "扭蛋", "抽卡机制", "Loot Box"]
domain: game
category: progression
plain_zh: "花游戏货币随机抽角色或道具，稀有的东西概率很低。"
plain_en: "Spend in-game currency on random draws for characters or items, where rare ones have low odds."
prompt_zh: "设计一个抽卡界面：单抽和十连抽两个按钮，抽卡时卡片翻转揭晓，五星卡出现金色光效；界面角落有「概率说明」入口，列出每种稀有度的概率和保底规则（90 抽内必出五星）。"
prompt_en: "Design a gacha screen with single and 10-pull buttons. Cards flip to reveal results, with a gold glow for 5-star pulls. A \"Rates\" link in the corner lists the odds for each rarity and the pity rule (a guaranteed 5-star within 90 pulls)."
related: ["loot-table", "grinding", "power-creep"]
demo: demo.html
phrases_zh: ["花钱随机抽角色", "十连抽"]
phrases_en: ["random character draws", "spend currency to pull for rare items"]
---
## 它是什么
名字来自日本的扭蛋机。抽卡的核心是**随机 + 稀有度**：大多数结果很普通，极少数非常稀有。很多游戏会加"保底"，抽到一定次数必出稀有。不少国家和地区要求公开抽卡概率。

## 什么时候用
- 免费下载、靠内购盈利的手机游戏
- 角色收集类游戏

## 和 Loot Table 有什么区别
| | Gacha | Loot Table |
|---|---|---|
| 是什么 | 一种收费和收集机制 | 决定掉什么的概率表 |
| 关系 | 背后就是一张概率表 | 抽卡、掉落都要用它 |

## 常见误用
- 不公开概率，或者用视觉效果误导玩家以为快抽到了。
