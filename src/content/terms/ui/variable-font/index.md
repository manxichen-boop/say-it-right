---
term_en: "Variable Font"
term_zh: "可变字体"
aliases: ["Variable Typeface", "可变粗细字体", "动态字重"]
domain: ui
category: visual
plain_zh: "一个字体文件里包含从极细到极粗的所有粗细，可以平滑地变来变去。"
plain_en: "One font file that contains every weight from hairline to black, so text can shift smoothly between them."
prompt_zh: "标题使用可变字体，字重范围 200～900：页面加载时标题从 200 平滑变到 800，鼠标悬停在每个字母上时该字母变到 900，移开后恢复。"
prompt_en: "Use a variable font for the headline with a weight range of 200–900: on load, animate it smoothly from 200 to 800, and make each letter go to 900 on hover, returning when the mouse leaves."
related: ["microinteraction", "marquee"]
demo: demo.html
phrases_zh: ["字可以慢慢变粗变细", "粗细能动的字体"]
phrases_en: ["font that changes thickness smoothly", "animated font weight"]
---
## 它是什么
普通字体每种粗细是一个单独文件，只能在几档之间跳。可变字体把**整条粗细（有的还包括宽窄、倾斜）做成一个连续的滑杆**，任意数值都能用，所以能做出字重平滑变化的动画。

## 什么时候用
- 标题、品牌字的动效
- 想用很多种粗细但不想加载很多字体文件

## 和 普通字体（静态字体） 有什么区别
| | Variable Font | Static font |
|---|---|---|
| 粗细 | 任意数值，连续变化 | 只有几档（400、700……） |
| 文件 | 一个文件 | 每种粗细一个文件 |
| 能做动画吗 | 能平滑过渡 | 只能跳变 |

## 常见误用
- 正文也跟着字重动来动去，读起来很累。
