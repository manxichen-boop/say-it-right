---
term_en: "Carousel"
term_zh: "轮播图"
aliases: ["Slider", "Slideshow", "走马灯", "Banner 轮播"]
domain: ui
category: layout
plain_zh: "同一块位置里放好几张图，左右切换或者自动一张张换。"
plain_en: "Several slides share one spot and you swipe or click through them, or they change on their own."
prompt_zh: "首页顶部做一个轮播图：3 张横幅图片，每 5 秒自动切到下一张，左右两侧有箭头按钮，底部有 3 个小圆点表示当前是第几张；鼠标悬停时暂停自动播放。"
prompt_en: "Add a carousel at the top of the homepage with 3 banner slides. Auto-advance every 5 seconds, show left/right arrow buttons and 3 dots at the bottom for the current slide, and pause autoplay on hover."
related: ["marquee", "tabs"]
demo: demo.html
phrases_zh: ["左右切换的大图", "自动换的横幅"]
phrases_en: ["images that slide left and right", "rotating banner"]
---
## 它是什么
轮播图让好几张内容**轮流占用同一块地方**。常见的有：底部一排小圆点、左右箭头、手机上可以左右滑。

## 什么时候用
- 商品详情的多张照片
- 新手引导的几页介绍
- 活动横幅（但要慎用，见下）

## 和 Marquee 有什么区别
| | Carousel | Marquee |
|---|---|---|
| 怎么动 | 一张一张切换，会停住 | 一直匀速滚动，不停 |
| 用户能控制吗 | 能，点箭头或圆点 | 通常只能悬停暂停 |

## 常见误用
- 把最重要的信息放在第 2、3 张，大多数人只看第一张。
- 自动切换太快，用户还没读完就换走了。
