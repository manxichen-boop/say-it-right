---
term_en: "Tooltip"
term_zh: "工具提示"
aliases: ["Hint", "悬停提示", "文字气泡"]
domain: ui
category: overlay
plain_zh: "鼠标停在某个东西上时，旁边冒出一个小气泡说明它是什么。"
plain_en: "A tiny bubble that explains something when you hover over it."
prompt_zh: "给工具栏里每个只有图标的按钮加上 tooltip：鼠标悬停 300 毫秒后，在按钮上方显示一个黑底白字的小气泡，写着按钮功能，比如「加粗」。"
prompt_en: "Add a tooltip to every icon-only button in the toolbar: after hovering for 300ms, show a small black bubble with white text above the button describing what it does, e.g. \"Bold\"."
related: ["popover"]
demo: demo.html
phrases_zh: ["鼠标放上去出现的说明", "悬停小气泡"]
phrases_en: ["text that shows on hover", "hover hint bubble"]
---

## 它是什么
Tooltip 只放一小段文字，不能放按钮或链接。手机上没有"悬停"，所以通常改成长按触发或者干脆不用。

## 什么时候用
- 只有图标没有文字的按钮
- 缩写或者容易误解的名词

## 和 Popover 有什么区别
| | Tooltip | Popover |
|---|---|---|
| 触发方式 | 悬停 | 点击 |
| 能放什么 | 一小段文字 | 按钮、表单、任何内容 |
| 鼠标移开 | 立刻消失 | 保持显示，直到点外面 |
