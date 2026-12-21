---
term_en: "Sticky Header"
term_zh: "吸顶导航"
aliases: ["Sticky Nav", "Fixed Header", "固定顶栏"]
domain: ui
category: navigation
plain_zh: "往下滚动页面时，顶部导航栏一直贴在屏幕最上面不走。"
plain_en: "The top navigation bar stays pinned to the top of the screen while you scroll down."
prompt_zh: "把网站顶部导航做成吸顶导航：页面往下滚动时导航栏固定在屏幕顶部，背景变成半透明白色并加一条细细的底边线；回到页面顶部时恢复透明背景。"
prompt_en: "Make the site header sticky: as the page scrolls, it stays pinned to the top, gets a semi-transparent white background and a thin bottom border. Back at the very top it returns to a transparent background."
related: ["hamburger-menu", "tabs"]
demo: demo.html
phrases_zh: ["滚动时顶栏不动", "导航一直在上面"]
phrases_en: ["menu bar stays at top when scrolling", "header follows you down the page"]
---
## 它是什么
普通导航栏会随页面一起滚走。吸顶导航滚到顶部后就**贴住屏幕上沿**，用户读到哪里都能随时切换页面或搜索。CSS 里一般用 `position: sticky` 实现。

## 什么时候用
- 内容很长的文章、文档
- 电商、后台等需要随时搜索或切换的页面

## 和 Hamburger Menu 有什么区别
| | Sticky Header | Hamburger Menu |
|---|---|---|
| 解决的问题 | 滚远了找不到导航 | 屏幕太窄放不下导航 |
| 常一起用吗 | 会：手机上吸顶栏里常放一个汉堡按钮 | 会 |

## 常见误用
- 吸顶栏做得太高，在手机上占掉四分之一屏幕。
