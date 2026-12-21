---
term_en: "Breadcrumb"
term_zh: "面包屑导航"
aliases: ["Breadcrumbs", "Breadcrumb Trail", "路径导航"]
domain: ui
category: navigation
plain_zh: "页面顶部一行小字，显示\"你现在在哪\"，比如 首页 › 数码 › 耳机。"
plain_en: "A small line at the top showing where you are, like Home › Electronics › Headphones."
prompt_zh: "在商品页顶部加面包屑导航：首页 › 数码 › 耳机 › 当前商品名，前面几级是可点击的灰色链接，用 › 分隔，最后一级是黑色不可点击的文字。"
prompt_en: "Add breadcrumb navigation at the top of the product page: Home › Electronics › Headphones › current product name. Earlier levels are clickable grey links separated by ›, and the last level is black, non-clickable text."
related: ["tabs", "sidebar"]
demo: demo.html
phrases_zh: ["显示你在哪一层的小字", "首页 > 分类 > 商品"]
phrases_en: ["shows where you are on the site", "home > category > item"]
---

## 它是什么
名字来自童话《汉赛尔与格莱特》：兄妹俩沿路撒面包屑来记住回家的路。用户可以一键跳回上面任意一级。

## 什么时候用
- 层级很深的网站：电商、文档、文件管理
- 用户可能从搜索直接进入深层页面的情况

## 和 Tabs 有什么区别
| | Breadcrumb | Tabs |
|---|---|---|
| 表示的关系 | 上下级（层级） | 同一级的并列内容 |
| 作用 | 告诉你在哪、怎么回去 | 在同级内容间切换 |
