---
term_en: "Spinner"
term_zh: "加载转圈"
aliases: ["Loading Spinner", "Loader", "菊花", "转圈圈"]
domain: ui
category: feedback
plain_zh: "一个不停转圈的小图标，表示\"正在加载，请稍等\"。"
plain_en: "A small spinning icon that means \"loading, please wait\"."
prompt_zh: "点击「提交」后，按钮文字换成一个白色小转圈加「提交中…」，按钮变成不可点击；请求完成后恢复原样并弹出成功提示。"
prompt_en: "After \"Submit\" is clicked, replace the button label with a small white spinner and \"Submitting…\", and disable the button. When the request finishes, restore it and show a success toast."
related: ["skeleton-screen", "progress-bar"]
demo: demo.html
phrases_zh: ["一直转的圈圈", "加载中的转圈图标"]
phrases_en: ["spinning loading circle", "wait icon that goes round"]
---
## 它是什么
转圈只告诉用户"**我在忙，没死机**"，但不说还要等多久。中文开发者常戏称它为"菊花"。

## 什么时候用
- 按钮点击后等待接口返回
- 1～3 秒的短暂等待

## 和 Skeleton Screen 有什么区别
| | Spinner | Skeleton Screen |
|---|---|---|
| 展示的是 | 一个转圈图标 | 页面的大致轮廓 |
| 用户感觉 | 在等 | 内容快出来了 |
| 适合 | 按钮、局部的小等待 | 整页或整块内容加载 |

## 常见误用
- 整页白屏只有中间一个转圈，等久了用户以为卡死了。
