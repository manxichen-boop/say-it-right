---
term_en: "Frame Rate (FPS)"
term_zh: "帧率"
aliases: ["FPS", "Frames per Second", "刷新率"]
domain: game
category: tech
plain_zh: "游戏每秒画出多少张画面。数字越高，动起来越顺。"
plain_en: "How many images the game draws per second. Higher means smoother motion."
prompt_zh: "把游戏锁定在 60 帧：所有移动都乘以每帧经过的时间（delta time），这样帧率掉到 30 时速度不变；屏幕右上角显示当前 FPS，低于 50 时变红。"
prompt_en: "Target 60 fps: multiply all movement by delta time so speed stays the same even if the frame rate drops to 30. Show the current FPS at the top right, turning red below 50."
related: ["input-latency", "level-of-detail"]
demo: demo.html
phrases_zh: ["画面卡不卡", "每秒多少帧"]
phrases_en: ["game feels choppy", "frames per second"]
---
## 它是什么
游戏画面其实是一张张图快速翻过去。30 帧能玩，60 帧明显更顺，竞技游戏常追 120 帧以上。掉帧时画面一顿一顿，操作也会变慢。

## 什么时候用
- 判断游戏卡不卡
- 写移动代码时用 delta time，避免机器快慢影响游戏速度

## 和 Input Latency 有什么区别
| | Frame Rate | Input Latency |
|---|---|---|
| 衡量 | 画面顺不顺 | 操作跟不跟手 |
| 单位 | 帧 / 秒 | 毫秒 |

## 常见误用
- 移动速度按"每帧多少像素"写死，结果在快的电脑上角色跑得飞快。
