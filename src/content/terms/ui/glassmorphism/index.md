---
term_en: "Glassmorphism"
term_zh: "毛玻璃"
aliases: ["Frosted Glass", "Glass UI", "玻璃拟态"]
domain: ui
category: visual
plain_zh: "半透明的面板把背后的东西模糊掉，像一块磨砂玻璃。"
plain_en: "A see-through panel that blurs whatever is behind it, like frosted glass."
prompt_zh: "在彩色渐变背景上放一张毛玻璃卡片：白色 15% 透明度背景、背景模糊 20px、1px 半透明白色描边和柔和阴影，卡片上的文字用白色。"
prompt_en: "Place a frosted-glass card over a colorful gradient background: 15% white fill, 20px background blur, a 1px semi-transparent white border and a soft shadow, with white text on the card."
related: ["neumorphism", "modal"]
demo: demo.html
phrases_zh: ["磨砂玻璃效果", "半透明模糊的卡片"]
phrases_en: ["frosted glass effect", "blurry see through card"]
---
## 它是什么
毛玻璃用"半透明 + 背景模糊"做出磨砂玻璃的质感，CSS 里靠 `backdrop-filter: blur()` 实现。它要放在**有颜色、有内容的背景上**才看得出效果。

## 什么时候用
- 悬浮在图片或渐变上的导航栏、弹窗
- 音乐、天气这类背景色彩丰富的界面

## 和 Neumorphism 有什么区别
| | Glassmorphism | Neumorphism |
|---|---|---|
| 质感 | 磨砂玻璃，透出背景 | 软塑料，从背景里凸出来 |
| 需要什么背景 | 有颜色、有图案 | 纯色、浅色 |

## 常见误用
- 背后是复杂图片时文字对比度不够，看不清。
- 在纯白背景上用毛玻璃，等于什么效果都没有。
