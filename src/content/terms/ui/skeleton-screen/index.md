---
term_en: "Skeleton Screen"
term_zh: "骨架屏"
aliases: ["Skeleton Loader", "Skeleton", "占位加载"]
domain: ui
category: feedback
plain_zh: "内容还没加载出来时，先用灰色方块画出页面的大致轮廓。"
plain_en: "While content loads, grey blocks sketch out the shape of the page first."
prompt_zh: "文章列表加载时显示骨架屏：每条用一个灰色圆形头像占位加两条长短不一的灰色横条，带从左到右的微光闪动动画，数据回来后替换成真实内容。"
prompt_en: "Show a skeleton screen while the article list loads: each item is a grey circle avatar plus two grey bars of different lengths, with a left-to-right shimmer animation, replaced by real content when data arrives."
related: ["spinner"]
demo: demo.html
phrases_zh: ["加载时的灰色方块", "内容出来前的占位"]
phrases_en: ["grey boxes while loading", "placeholder before content loads"]
---

## 它是什么
骨架屏让用户提前知道"东西会长成什么样"，等待时感觉更快、更不焦虑。Facebook、YouTube 加载时都在用。

## 什么时候用
- 列表、卡片、个人主页这种结构固定的页面
- 加载时间超过半秒的内容

## 和 Spinner 有什么区别
| | Skeleton Screen | Spinner |
|---|---|---|
| 样子 | 页面轮廓的灰色方块 | 一个转圈的图标 |
| 用户感受 | 知道要出现什么，感觉更快 | 只知道"在等" |
