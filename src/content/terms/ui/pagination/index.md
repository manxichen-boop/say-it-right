---
term_en: "Pagination"
term_zh: "分页"
aliases: ["Pager", "页码", "翻页"]
domain: ui
category: navigation
plain_zh: "内容太多时分成很多页，底部用一排页码切换。"
plain_en: "Long lists are split into pages, with a row of page numbers at the bottom to move between them."
prompt_zh: "在搜索结果列表底部加分页：显示「上一页」「1 2 3 … 10」「下一页」，当前页用黄色胶囊高亮，第一页时「上一页」置灰不可点。"
prompt_en: "Add pagination under the search results: Previous, \"1 2 3 … 10\", Next. Highlight the current page with a yellow pill, and disable Previous on page 1."
related: ["infinite-scroll"]
demo: demo.html
phrases_zh: ["底部的 1 2 3 页码", "一页一页翻"]
phrases_en: ["page numbers at the bottom", "next page buttons"]
---
## 它是什么
分页把一长串内容切成一页一页，用户能知道**一共有多少、现在在第几页**，也能直接跳到某一页、分享某一页的链接。

## 什么时候用
- 搜索结果、商品列表、后台表格
- 用户需要回头找"刚才那个"的场景

## 和 Infinite Scroll 有什么区别
| | Pagination | Infinite Scroll |
|---|---|---|
| 怎么加载更多 | 点页码 | 滚到底自动加载 |
| 能跳到第 8 页吗 | 能 | 不能 |
| 适合 | 找东西 | 随便逛 |
