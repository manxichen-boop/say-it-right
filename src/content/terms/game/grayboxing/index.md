---
term_en: "Grayboxing"
term_zh: "灰盒搭建"
aliases: ["Blockout", "Whitebox", "白模"]
domain: game
category: level-design
plain_zh: "先用灰色方块搭出关卡，把路线和玩法调好玩，再去做美术。"
plain_en: "Building a level out of plain grey blocks to get the layout and play right before any art goes in."
prompt_zh: "先用灰盒搭这一关：只用灰色立方体和斜坡表示地面、墙和掩体，敌人用红色胶囊体，终点用绿色方块，先测试跳跃距离和战斗路线，不加任何贴图。"
prompt_en: "Graybox this level first: grey cubes and ramps for ground, walls and cover, red capsules for enemies, a green block for the goal. Test jump distances and combat routes with no textures at all."
related: ["vertical-slice", "checkpoint"]
demo: demo.html
phrases_zh: ["先用方块搭关卡", "没有美术的测试关卡"]
phrases_en: ["block out level first", "grey box level prototype"]
---
## 它是什么
美术做好再发现关卡不好玩，改起来非常贵。灰盒只用方块，改一下就几分钟，可以反复测：跳得过去吗？掩体够不够？路会不会迷？

## 什么时候用
- 每个新关卡的第一步
- 让 AI 先出可玩原型的时候

## 和 Vertical Slice 有什么区别
| | Grayboxing | Vertical Slice |
|---|---|---|
| 完成度 | 只有形状和玩法 | 某一段做到上线品质 |
| 目的 | 试关卡好不好玩 | 证明整个游戏能做成什么样 |

## 常见误用
- 在灰盒阶段就去抠美术细节，浪费时间。
