---
term_en: "Popover"
term_zh: "弹出框"
aliases: ["Popup", "浮层", "Flyout"]
domain: ui
category: overlay
plain_zh: "点击一个按钮后，旁边弹出一个小卡片，里面可以放按钮和选项。"
plain_en: "Click a button and a small card appears next to it, which can hold buttons and options."
prompt_zh: "点击头像时，在头像正下方弹出一个 popover 小卡片，显示用户名、邮箱，以及「设置」和「退出登录」两个按钮，点击卡片外面任何地方就关闭。"
prompt_en: "When the avatar is clicked, show a popover card right below it with the user name, email, and \"Settings\" and \"Log out\" buttons. Clicking anywhere outside closes it."
related: ["tooltip", "modal", "dropdown-menu"]
demo: demo.html
phrases_zh: ["点一下旁边弹出的小卡片", "头像下拉的小框"]
phrases_en: ["small card that pops up when clicked", "menu under the avatar"]
---

## 它是什么
Popover 贴着触发它的按钮出现，不会让背景变暗，所以比 Modal 轻量得多。

## 什么时候用
- 用户菜单、快捷设置
- 颜色选择器、日期选择器

## 和 Tooltip 有什么区别
| | Popover | Tooltip |
|---|---|---|
| 触发方式 | 点击 | 悬停 |
| 能放什么 | 任何内容，包括按钮 | 只有文字 |
