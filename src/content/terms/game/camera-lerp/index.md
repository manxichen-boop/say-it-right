---
term_en: "Camera Lerp"
term_zh: "镜头平滑跟随"
aliases: ["Smooth Follow", "Camera Smoothing", "镜头缓动"]
domain: game
category: camera
plain_zh: "镜头不是死死贴着角色，而是慢半拍、平滑地追上去。"
plain_en: "Instead of locking onto the character, the camera follows a beat behind and glides to catch up."
prompt_zh: "把镜头改成平滑跟随：每帧镜头位置向角色位置靠近剩余距离的 10%，角色急停时镜头会柔和地追上并停下，不要瞬间对齐。"
prompt_en: "Make the camera follow smoothly: each frame, move it 10% of the remaining distance toward the player, so when the player stops suddenly the camera glides in and settles instead of snapping."
related: ["camera-dead-zone", "camera-look-ahead", "screen-shake"]
demo: demo.html
phrases_zh: ["镜头慢慢跟上角色", "画面跟随不生硬"]
phrases_en: ["camera smoothly follows player", "camera lags behind a bit"]
---
## 它是什么
Lerp 是"线性插值"的缩写。镜头每一帧只走剩下距离的一小部分，所以离得远时追得快、快到时变慢，**看起来像有一个摄影师在跟拍**，而不是镜头焊死在角色身上。

## 什么时候用
- 几乎所有需要镜头跟随的 2D、3D 游戏
- 角色移动速度变化大的时候

## 和 Camera Dead Zone 有什么区别
| | Camera Lerp | Camera Dead Zone |
|---|---|---|
| 解决的问题 | 跟随太生硬 | 小动作也让镜头乱晃 |
| 做法 | 慢半拍地追 | 在一个范围内镜头不动 |

## 常见误用
- 跟随系数太小，角色跑出屏幕了镜头还没跟上。
