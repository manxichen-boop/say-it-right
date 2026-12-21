---
term_en: "Infinite Scroll"
term_zh: "无限滚动"
aliases: ["Endless Scroll", "滚动加载", "下拉加载更多"]
domain: ui
category: navigation
plain_zh: "滚到页面底部时自动加载下一批内容，永远刷不到头。"
plain_en: "When you reach the bottom, the next batch loads automatically, so the list never seems to end."
prompt_zh: "把动态列表改成无限滚动：用户滚到距离底部 300px 时自动加载下 20 条，加载时底部显示 3 个骨架卡片；全部加载完后显示「没有更多了」。"
prompt_en: "Turn the feed into infinite scroll: when the user is 300px from the bottom, load the next 20 items, showing three skeleton cards while loading. When everything is loaded, show \"You're all caught up\"."
related: ["pagination", "skeleton-screen"]
demo: demo.html
phrases_zh: ["刷不到底的列表", "滑到底自动加载"]
phrases_en: ["feed that never ends", "loads more when you reach the bottom"]
---
## 它是什么
无限滚动不需要用户点"下一页"，**滑到哪里就加载到哪里**。社交媒体的信息流基本都是这样，它让人很容易一直刷下去。

## 什么时候用
- 社交动态、图片瀑布流、短视频
- 用户只是随便逛、不需要回头找的内容

## 和 Pagination 有什么区别
| | Infinite Scroll | Pagination |
|---|---|---|
| 用户要做什么 | 只要往下滑 | 点页码 |
| 页脚还看得到吗 | 很难，一直在加载 | 看得到 |

## 常见误用
- 页面底部放了重要链接（联系方式、备案号），却用了无限滚动，用户永远滑不到。
