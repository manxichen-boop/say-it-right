---
term_en: "Parallax Scrolling"
term_zh: "视差滚动"
aliases: ["Parallax", "视差效果"]
domain: ui
category: motion
plain_zh: "滚动页面时，远处的背景移动得慢、近处的东西移动得快，产生纵深感。"
plain_en: "As you scroll, the background moves slower than the foreground, which creates a sense of depth."
prompt_zh: "首屏做视差滚动：背景的山脉图层以 0.3 倍速度移动，中间的云层 0.6 倍，前景标题正常速度；系统开启「减少动态效果」时关闭视差。"
prompt_en: "Add parallax to the hero: the mountain background layer moves at 0.3× scroll speed, the clouds at 0.6×, and the headline at normal speed. Turn it off when the system has \"reduce motion\" on."
related: ["marquee", "hero-section"]
demo: demo.html
phrases_zh: ["背景比前景滚得慢", "滚动时有层次的立体感"]
phrases_en: ["background moves slower when scrolling", "3d depth scrolling effect"]
---
## 它是什么
坐车看窗外时，远处的山几乎不动，近处的树飞快闪过，这就是视差。网页里让**不同图层以不同速度滚动**，平面的页面就有了前后层次。

## 什么时候用
- 品牌官网、活动页的首屏
- 讲故事的长页面

## 和 Marquee 有什么区别
| | Parallax Scrolling | Marquee |
|---|---|---|
| 谁在驱动 | 用户滚动页面 | 自己一直在动 |
| 效果 | 前后层次、纵深感 | 横向流动 |

## 常见误用
- 视差幅度太大，滚动时页面晃得让人头晕。
- 手机上卡顿，因为每次滚动都在重新计算。
