---
term_en: "Camera Look-Ahead"
term_zh: "镜头前瞻"
aliases: ["Look-Ahead", "Camera Lead", "镜头超前"]
domain: game
category: camera
plain_zh: "镜头稍微往角色面朝的方向多看一点，让玩家看清前面有什么。"
plain_en: "The camera leans a little ahead in the direction the character faces, so players can see what is coming."
prompt_zh: "给横版镜头加前瞻：角色朝右跑时镜头中心向右偏移屏幕宽度的 15%，转身时偏移量在 0.5 秒内平滑移到另一侧；站着不动时慢慢回到正中。"
prompt_en: "Add look-ahead to the side-scrolling camera: when the player runs right, offset the camera 15% of the screen width to the right; on turning around, glide the offset to the other side over 0.5 seconds; drift back to center when standing still."
related: ["camera-lerp", "camera-dead-zone"]
demo: demo.html
phrases_zh: ["镜头往前多看一点", "看到前方更多"]
phrases_en: ["camera shows more ahead of player", "see further in front"]
---
## 它是什么
角色站在屏幕正中间时，前方和身后看到的一样多，可是危险都在前方。前瞻让镜头**往前进方向偏一些**，给玩家更多反应时间。

## 什么时候用
- 跑得快的横版游戏
- 赛车、射击等需要预判前方的游戏

## 和 Camera Dead Zone 有什么区别
| | Camera Look-Ahead | Camera Dead Zone |
|---|---|---|
| 镜头位置 | 偏向前进方向 | 角色在框内就不动 |
| 目的 | 看到更远的前方 | 画面稳定 |

## 常见误用
- 频繁转身时偏移来回切换太快，画面左右甩。
