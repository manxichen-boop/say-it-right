---
term_en: "Sprite Sheet"
term_zh: "精灵图"
aliases: ["Sprite Atlas", "雪碧图", "序列帧图"]
domain: game
category: tech
plain_zh: "把一个角色的所有动画帧排在一张大图里，游戏按顺序一格格切出来播放。"
plain_en: "All of a character's animation frames laid out on one big image, which the game cuts up and plays in order."
prompt_zh: "用一张 8×4 的精灵图做角色动画：每格 32×32 像素，第 1 行待机 4 帧、第 2 行跑步 8 帧、第 3 行跳跃 3 帧、第 4 行受击 2 帧，每秒播放 12 帧，像素缩放时不要模糊。"
prompt_en: "Animate the character from an 8×4 sprite sheet: each cell is 32×32 px; row 1 idle (4 frames), row 2 run (8), row 3 jump (3), row 4 hurt (2). Play at 12 fps and keep pixels sharp when scaled."
related: ["tilemap", "squash-and-stretch"]
demo: demo.html
phrases_zh: ["一张图里排满动画帧", "角色动画用的格子图"]
phrases_en: ["animation frames in one image", "grid of character poses"]
---
## 它是什么
2D 游戏的角色动画大多就是"翻页动画"。精灵图把每一页排进同一张图，程序只要知道每格多大、哪一行是什么动作，就能切出来播。

## 什么时候用
- 2D 角色、敌人、特效的帧动画
- 让 AI 帮你写读取和播放动画的代码时

## 和 Tilemap 有什么区别
| | Sprite Sheet | Tilemap |
|---|---|---|
| 里面是 | 同一个东西的不同帧 | 可拼接的地面、墙等小块 |
| 用来 | 做动画 | 拼地图 |

## 常见误用
- 每帧大小不一样，切出来的动画会抖。
