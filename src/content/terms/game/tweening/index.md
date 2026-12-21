---
term_en: "Tweening"
term_zh: "补间动画"
aliases: ["Tween", "Inbetweening", "补间"]
domain: game
category: visuals
plain_zh: "只告诉程序起点和终点，中间的每一帧由它自动算出来。"
plain_en: "You give only the start and end, and the program fills in every frame in between."
prompt_zh: "用补间动画做拾取反馈：金币被拾取时用 0.3 秒从原位置移动到左上角的金币栏，缓动用 ease-in，同时从 1 倍缩到 0.5 倍。"
prompt_en: "Use a tween for pickups: when a coin is collected, move it from where it is to the coin counter at the top left over 0.3 seconds with ease-in, scaling from 1x down to 0.5x."
related: ["easing", "camera-lerp"]
demo: demo.html
phrases_zh: ["从 A 平滑移动到 B", "自动生成中间的动画"]
phrases_en: ["smoothly move from A to B", "auto animate between two points"]
---
## 它是什么
补间省掉了一帧帧画动画的活儿：给出起点、终点、时长和缓动方式，中间的位置、大小、颜色都会被算出来。界面弹窗、道具飞入、镜头移动都常用它。

## 什么时候用
- UI 元素出现和消失
- 道具飞向背包、数字滚动

## 和 Easing 有什么区别
| | Tweening | Easing |
|---|---|---|
| 决定什么 | 从哪到哪、多久 | 中间快慢怎么变 |
| 关系 | 一次补间动画 | 补间动画里的速度曲线 |

## 常见误用
- 什么都用线性补间，动作看起来像机器。
