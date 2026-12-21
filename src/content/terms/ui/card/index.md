---
term_en: "Card"
term_zh: "卡片"
aliases: ["Card Component", "卡片式布局"]
domain: ui
category: layout
plain_zh: "一块带边框或阴影的小方块，把一件事的图片、标题、简介装在一起。"
plain_en: "A small box with a border or shadow that holds one item's picture, title and summary together."
prompt_zh: "把文章列表做成卡片网格：每张卡片上方是 16:9 封面图，下面是标题（最多两行）、一句简介和发布日期，卡片 12px 圆角、1px 浅灰边框，整张卡片都可以点击。"
prompt_en: "Show the articles as a grid of cards: a 16:9 cover image on top, then a title (max two lines), a one-line summary and the date. 12px rounded corners, a 1px light grey border, and the whole card is clickable."
related: ["bento-grid", "masonry-layout"]
demo: demo.html
phrases_zh: ["一块一块的小方框", "带图片和标题的小框"]
phrases_en: ["boxes with image and title", "content tiles"]
---
## 它是什么
卡片把**同一件事的信息打包成一块**，一眼就能看出哪些内容属于同一个东西。很多卡片排在一起，就成了卡片网格。

## 什么时候用
- 商品、文章、视频列表
- 后台里的一个个数据模块

## 和 Bento Grid 有什么区别
| | Card | Bento Grid |
|---|---|---|
| 它是什么 | 一个装内容的方块 | 很多方块拼成的布局 |
| 关系 | Bento Grid 的每一格常常是一张卡片 | 由卡片拼成 |

## 常见误用
- 卡片里再套卡片，层层边框，看起来又乱又挤。
- 卡片里只有标题，整页全是一样的框。
