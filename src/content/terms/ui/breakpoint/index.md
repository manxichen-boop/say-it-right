---
term_en: "Breakpoint"
term_zh: "断点"
aliases: ["Responsive Breakpoint", "Media Query", "响应式断点"]
domain: ui
category: layout
plain_zh: "屏幕宽度到了某个数值，页面布局就切换成另一种排法，比如从三列变成一列。"
plain_en: "A screen width at which the layout switches, for example from three columns to one."
prompt_zh: "设置 3 个响应式断点：宽度 ≥1024px 时卡片三列并显示侧边栏；640~1023px 两列、侧边栏收进汉堡菜单；<640px 一列，图片在上文字在下，按钮占满整行。"
prompt_en: "Set 3 responsive breakpoints: at ≥1024 px show three card columns and the sidebar; 640–1023 px two columns with the sidebar moved into a hamburger menu; below 640 px one column, image above text, full-width buttons."
related: ["masonry-layout", "hamburger-menu", "bento-grid"]
demo: demo.html
phrases_zh: ["屏幕变窄布局就变", "手机电脑显示不一样"]
phrases_en: ["layout changes on mobile", "responsive width switch"]
---
## 它是什么
同一个网页要在手机、平板、电脑上都好看，就要在几个宽度上"换排法"。这些宽度就叫断点，比如 640、1024 像素。

## 什么时候用
- 任何要在手机和电脑上都能看的页面
- 告诉 AI 每种宽度下的布局

## 和 Fluid Layout 有什么区别
| | Breakpoint | Fluid Layout |
|---|---|---|
| 变化方式 | 到某个宽度突然换排法 | 跟着宽度连续伸缩 |
| 一般 | 两者一起用 | 两者一起用 |

## 常见误用
- 只在电脑上调好，没检查手机宽度，文字挤成一条。
