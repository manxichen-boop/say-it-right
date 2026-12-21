---
term_en: "Drawer"
term_zh: "抽屉"
aliases: ["Side Sheet", "Off-canvas", "侧边栏弹出"]
domain: ui
category: overlay
plain_zh: "从屏幕边缘滑出来的一块面板，像拉开一个抽屉。"
plain_en: "A panel that slides in from the edge of the screen, like pulling out a drawer."
prompt_zh: "点击右上角的购物车图标时，从屏幕右侧滑出一个宽 360px 的抽屉，显示购物车商品列表，背景变暗，点击背景或右上角 × 关闭。"
prompt_en: "When the cart icon in the top-right is clicked, slide in a 360px-wide drawer from the right showing the cart items, dim the background, and close it on backdrop click or the × button."
related: ["modal", "bottom-sheet"]
demo: demo.html
phrases_zh: ["从旁边滑出来的面板", "侧边弹出的菜单"]
phrases_en: ["panel that slides in from the side", "side menu that slides out"]
---

## 它是什么
Drawer 不会完全挡住页面，用户还能看到原来的内容，所以适合放"辅助性"的东西。手机上从底部弹出的版本通常叫 Bottom Sheet。

## 什么时候用
- 购物车、筛选条件、设置面板
- 手机端的导航菜单

## 和 Modal 有什么区别
| | Drawer | Modal |
|---|---|---|
| 出现位置 | 屏幕边缘滑出 | 屏幕中间 |
| 内容长度 | 可以很长，能滚动 | 简短 |
| 打断感 | 较弱 | 强 |
