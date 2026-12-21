---
term_en: "Camera Dead Zone"
term_zh: "镜头死区"
aliases: ["Dead Zone", "Camera Window", "跟随框"]
domain: game
category: camera
plain_zh: "屏幕中间有一块看不见的框，角色在框里动时镜头不动，走出框才跟。"
plain_en: "An invisible box in the middle of the screen: the camera stays still while the character moves inside it and only follows once they leave."
prompt_zh: "给 2D 镜头加死区：屏幕中央设一个宽 20%、高 30% 的隐形框，角色在框内移动时镜头不动，角色碰到框边缘时镜头才推着框一起移动。"
prompt_en: "Give the 2D camera a dead zone: an invisible box in the center, 20% of the screen wide and 30% tall. The camera stays still while the player moves inside it and only moves when the player pushes against an edge."
related: ["camera-lerp", "camera-look-ahead"]
demo: demo.html
phrases_zh: ["角色小幅移动镜头不动", "镜头不要一直晃"]
phrases_en: ["camera does not move for small steps", "stop camera jitter"]
---
## 它是什么
如果镜头死死跟着角色，跳一下、退一步整个画面都在晃。死区让镜头**忽略小范围的移动**，画面稳定，玩家更容易判断距离。平台游戏常把死区做得竖向更高，跳跃时镜头不上下乱动。

## 什么时候用
- 平台跳跃游戏
- 需要稳定画面判断距离的游戏

## 和 Camera Lerp 有什么区别
| | Camera Dead Zone | Camera Lerp |
|---|---|---|
| 管的是 | 什么时候开始跟 | 怎么跟（快慢） |
| 常一起用吗 | 常一起用 | 常一起用 |
