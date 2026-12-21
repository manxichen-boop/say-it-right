---
term_en: "Marquee"
term_zh: "跑马灯"
aliases: ["Ticker", "Scrolling Text", "滚动字幕", "无限滚动文字"]
domain: ui
category: motion
plain_zh: "一行文字或图片不停地横向滚过去，首尾相接，像电子屏上的滚动字幕。"
plain_en: "A line of text or logos that keeps sliding sideways in a loop, like a scrolling news ticker."
prompt_zh: "在首页做一个跑马灯：一行大号粗体关键词从右往左匀速滚动，首尾无缝循环，词之间用 ★ 隔开；鼠标悬停时暂停，系统开启「减少动态效果」时停止滚动。"
prompt_en: "Add a marquee to the homepage: a row of large bold keywords scrolling right to left at a constant speed, looping seamlessly with ★ between words. Pause on hover and stop when the system has \"reduce motion\" on."
related: ["carousel", "parallax-scrolling"]
demo: demo.html
phrases_zh: ["一直横着滚动的文字", "滚动字幕条"]
phrases_en: ["text that keeps scrolling sideways", "moving ticker text"]
---
## 它是什么
跑马灯让内容**一直匀速横向滚动、首尾相接**。网页里常用来展示合作品牌的 logo 墙、关键词墙，或者营造热闹的氛围。实现上通常把内容复制一份接在后面，滚到一半时无缝回到开头。

## 什么时候用
- 合作伙伴 logo 墙
- 首页的关键词、标语装饰
- 新闻、价格的滚动播报

## 和 Carousel 有什么区别
| | Marquee | Carousel |
|---|---|---|
| 怎么动 | 一直匀速滚，不停 | 一张一张切换，会停住 |
| 一次看到几项 | 很多项同时在屏幕上 | 通常一次一项 |

## 常见误用
- 把重要信息放在跑马灯里，用户来不及读完就滚走了。
- 没有暂停方式，对晕动症用户不友好。
