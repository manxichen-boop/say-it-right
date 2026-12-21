---
term_en: "Masonry Layout"
term_zh: "瀑布流"
aliases: ["Masonry", "Waterfall Layout", "Pinterest 布局"]
domain: ui
category: layout
plain_zh: "高矮不一的卡片分几列排，每张都往上补空位，像砌砖墙。"
plain_en: "Cards of different heights stack in columns, each filling the nearest gap above it, like a brick wall."
prompt_zh: "把图片列表改成瀑布流布局：桌面 4 列、平板 3 列、手机 2 列，每张图片保持原始比例，卡片之间间距 12px，卡片按列往上填满空隙，不留大块空白。"
prompt_en: "Lay out the image gallery as a masonry layout: 4 columns on desktop, 3 on tablet, 2 on mobile. Keep each image's original aspect ratio, use 12px gaps, and let cards fill gaps upward with no big holes."
related: ["bento-grid", "infinite-scroll", "card"]
demo: demo.html
phrases_zh: ["高低不齐的图片墙", "一列一列往下排的卡片"]
phrases_en: ["uneven image wall", "pinterest style grid"]
---
## 它是什么
普通网格每一行等高，图片高矮不一时会留下空白。瀑布流**按列往下排**，每张卡片紧贴上面那张，所以整面墙没有缝隙，底部参差不齐。

## 什么时候用
- 图片、灵感收藏、作品集
- 卡片内容长短差别很大的列表

## 和 Bento Grid 有什么区别
| | Masonry Layout | Bento Grid |
|---|---|---|
| 格子大小 | 宽度一样，高度随内容 | 大小不一，事先设计好 |
| 排列方式 | 自动往空位填 | 人为安排每一格 |
| 常配合 | 无限滚动 | 固定的一屏展示 |

## 常见误用
- 用瀑布流展示有先后顺序的内容，顺序会被打乱，用户读起来很乱。
